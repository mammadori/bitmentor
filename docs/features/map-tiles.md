# The map's tiles

The maps of the site (the shop map, the shop page, the shop forms, the route page) are made of square images, the
tiles, drawn by OpenStreetMap. By default the site serves them itself: the visitor's browser asks the site for
`/tiles/{z}/{x}/{y}.png`, and OpenStreetMap never sees who is looking at the map.

## How it works

- Caddy sends `/tiles/` to the `tiles` service, an official nginx image pinned by digest, with no port of its own.
  Before it goes, Caddy drops the visitor's cookies, `Authorization` and `Referer`. A request that the browser marks as
  coming from another site (`Sec-Fetch-Site: cross-site`) gets a 403: the tiles are for this site's maps, not a free
  copy for others.
- The service asks `tile.openstreetmap.org` for a tile the first time someone wants it, and keeps it on disk in the
  `tiles_cache` volume. It sends none of the browser's headers: only the site's name (`User-Agent`) and the site's
  address (`Referer`), as OpenStreetMap's [tile usage policy](https://operations.osmfoundation.org/policies/tiles/) asks.
  Of OpenStreetMap's answer only the image and its times reach the browser: its other headers (HSTS, reports to third
  parties, its servers' names) would speak for the site's address, and a redirect gives no tile.
- A tile is kept as long as OpenStreetMap says (`Cache-Control`, `Expires`); 7 days, the policy's minimum, when it says
  nothing. When it is stale the service asks again with `If-Modified-Since`, one request even if many visitors want it
  at the same moment. An answer marked `no-cache` is never kept.
- Nothing is fetched ahead: only the tiles a visitor's map asks for. Zoom 0 to 19, the levels OpenStreetMap draws;
  any other address under `/tiles/` gets a 404, and so does a number written with zeros in front.
- The cache stays under `TILE_CACHE_SIZE` (2 GB by default): the tiles asked for least recently go first, and one that
  nobody asks for in `TILE_CACHE_INACTIVE` (30 days) goes anyway.
- The tiles already kept are served with no limit. Only the ones that must come from OpenStreetMap are counted: one
  address may ask for `TILE_RATE` of them a second (5, beyond a burst of `TILE_BURST`, 200), an IPv6 visitor counting
  as its whole /48, and the whole site for `TILE_SITE_RATE` (15 a second, beyond a burst of `TILE_SITE_BURST`, 150,
  which waits instead of failing). A tile that does not exist is not asked again for a day. Beyond that, a visitor gets the tile kept even if old, or a 429. The address stays
  in the service's memory, never in a log. All the visitors through the onion address come from the same address (the
  `tor` service), so they share one limit.
- On a site under construction the tiles follow the mode's rules: whoever may not see the site does not get them.
- The attribution, «© OpenStreetMap contributors», stays on every map.

## Settings

In the `.env`, all optional:

| Variable | Default | What it does |
| --- | --- | --- |
| `TILE_PROXY` | `on` | `off`: the browsers ask `tile.openstreetmap.org` directly, as before, and the service serves nothing |
| `TILE_USER_AGENT` | `bitmentor-tiles/1.0 (+<SITE_SCHEME>://<SITE_HOST>)` | Who the site is for OpenStreetMap. Write a page or an address where their operators can reach you |
| `TILE_REFERER` | `<SITE_SCHEME>://<SITE_HOST>/` | The site that shows the tiles |
| `TILE_CACHE_SIZE` | `2g` | The most disk the tiles may take |
| `TILE_CACHE_INACTIVE` | `30d` | A tile nobody asks for goes after this |
| `TILE_RATE`, `TILE_BURST` | `5r/s`, `200` | How fast one address may ask for tiles not kept yet |
| `TILE_SITE_RATE`, `TILE_SITE_BURST` | `15r/s`, `150` | How fast the whole site may ask OpenStreetMap |

`TILE_PROXY` is read by both Caddy and Django: after changing it, `docker compose up -d` restarts both.

OpenStreetMap does not recommend proxies in front of its servers, and allows them when they follow the rules above. A
community with many visitors can point the service at a tile provider it pays, or at its own tile server, with a
configuration of its own: `deploy/tiles.conf.template` is rewritten at every release, so mount another file in its place
from `compose.locale.yml`, which every script reads after `docker-compose.yml`:

```yaml
services:
  tiles:
    volumes: !override
      - type: bind
        source: /opt/bitmentor/my-tiles.conf.template
        target: /etc/nginx/templates/tiles.conf.template
        read_only: true
        bind:
          create_host_path: false
      - tiles_cache:/var/cache/tiles
```

 A site on `localhost` has no address OpenStreetMap can reach: write a `TILE_USER_AGENT` with
one.

The service has a healthcheck (`/tiles/health`), and `check.sh` tells when it does not run: the site answers without
it, its maps without tiles. With `ACCESS_LOG=on` the tiles are not written in the access log: a site that must look into an abuse of the tiles turns
that off in its own `Caddyfile`.

## In a community's theme

`base.html` writes the address of a tile in `<meta name="tiles" content="…">`. A map of the theme reads it the same way
the software's maps do:

```js
L.tileLayer(document.querySelector("meta[name=tiles]")?.content || "https://tile.openstreetmap.org/{z}/{x}/{y}.png", {…})
```

A community whose theme has a `base.html` of its own must add the line `<meta name="tiles" content="{{ tiles.url }}">`
to its `<head>`: without it the software's maps fall back to `tile.openstreetmap.org`, and the visitors' addresses
reach OpenStreetMap again.

A theme that still writes `tile.openstreetmap.org` keeps working: the CSP still allows it. Its visitors' addresses
reach OpenStreetMap, though, and a `<link rel="preconnect">` to OpenStreetMap does the same even before the map
opens. The address search (Nominatim) is a different service, with its own policy: the software does not proxy it.

## Checking it

```bash
curl -sI https://<site>/tiles/12/2170/1478.png | grep -i 'content-type\|cache-control'
```

An `image/png` with OpenStreetMap's `cache-control` means the tile came. The cache itself is in the `tiles_cache`
volume: `docker compose exec tiles du -sh /var/cache/tiles`. A tile that reads «Access blocked» means OpenStreetMap refused the
service: check `TILE_USER_AGENT` and `TILE_REFERER` (see [their page about blocks](https://wiki.openstreetmap.org/wiki/Blocked)).
