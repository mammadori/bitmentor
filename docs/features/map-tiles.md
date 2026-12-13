# The map's tiles

The maps of the site (the shop map, the shop page, the shop forms, the route page) are made of square images, the
tiles, drawn by OpenStreetMap. By default the site serves them itself: the visitor's browser asks the site for
`/tiles/{z}/{x}/{y}.png`, and OpenStreetMap never sees who is looking at the map.

## How it works

- Caddy sends `/tiles/` to the `tiles` service, an official nginx image pinned by digest, with no port of its own.
  Before it goes, Caddy drops the visitor's cookies, `Authorization` and `Referer`.
- The service asks `tile.openstreetmap.org` for a tile the first time someone wants it, and keeps it on disk in the
  `tiles_cache` volume. It sends none of the browser's headers: only the site's name (`User-Agent`) and the site's
  address (`Referer`), as OpenStreetMap's [tile usage policy](https://operations.osmfoundation.org/policies/tiles/) asks.
- A tile is kept as long as OpenStreetMap says (`Cache-Control`, `Expires`); 7 days, the policy's minimum, when it says
  nothing. When it is stale the service asks again with `If-Modified-Since`, one request even if many visitors want it
  at the same moment. An answer marked `no-cache` is never kept.
- Nothing is fetched ahead: only the tiles a visitor's map asks for. Zoom 0 to 19, the levels OpenStreetMap draws;
  any other address under `/tiles/` gets a 404.
- The cache stays under `TILE_CACHE_SIZE` (2 GB by default): the tiles asked for least recently go first, and one that
  nobody asks for in `TILE_CACHE_INACTIVE` (30 days) goes anyway.
- One address that asks too fast (more than `TILE_RATE`, 20 a second, beyond a burst of `TILE_BURST`, 200) gets a 429:
  a robot cannot make the site scrape OpenStreetMap. The address stays in the service's memory, never in a log. All the
  visitors through the onion address come from the same address (the `tor` service), so they share one limit.
- On a site under construction the tiles follow the mode's rules: whoever may not see the site does not get them.
- The attribution, «© OpenStreetMap contributors», stays on every map.

## Settings

In the `.env`, all optional:

| Variable | Default | What it does |
| --- | --- | --- |
| `TILE_PROXY` | `on` | `off`: the browsers ask `tile.openstreetmap.org` directly, as before, and the service serves nothing |
| `TILE_USER_AGENT` | `bitmentor-tiles/1.0 (+https://<SITE_HOST>)` | Who the site is for OpenStreetMap. Write a page or an address where their operators can reach you |
| `TILE_REFERER` | `https://<SITE_HOST>/` | The site that shows the tiles |
| `TILE_CACHE_SIZE` | `2g` | The most disk the tiles may take |
| `TILE_CACHE_INACTIVE` | `30d` | A tile nobody asks for goes after this |
| `TILE_RATE`, `TILE_BURST` | `20r/s`, `200` | How fast one address may ask |

`TILE_PROXY` is read by both Caddy and Django: after changing it, `docker compose up -d` restarts both.

OpenStreetMap does not recommend proxies in front of its servers, and allows them when they follow the rules above. A
community with many visitors can point the service at a tile provider it pays, or at its own tile server, by changing
`tiles/tiles.conf.template`.

## In a community's theme

`base.html` writes the address of a tile in `<meta name="tiles" content="…">`. A map of the theme reads it the same way
the software's maps do:

```js
L.tileLayer(document.querySelector("meta[name=tiles]")?.content || "https://tile.openstreetmap.org/{z}/{x}/{y}.png", {…})
```

A theme that still writes `tile.openstreetmap.org` keeps working: the CSP still allows it. Its visitors' addresses
reach OpenStreetMap, though, and a `<link rel="preconnect">` to OpenStreetMap does the same even before the map
opens. The address search (Nominatim) is a different service, with its own policy: the software does not proxy it.

## Checking it

```bash
curl -sI https://<site>/tiles/12/2170/1478.png | grep -i 'x-tile-cache\|cache-control'
```

The first request says `MISS`, the next `HIT`. A tile that reads «Access blocked» means OpenStreetMap refused the
service: check `TILE_USER_AGENT` and `TILE_REFERER` (see [their page about blocks](https://wiki.openstreetmap.org/wiki/Blocked)).
