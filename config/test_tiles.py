"""The map's tiles from the site (TILE_PROXY, config/tiles.py, docs/features/map-tiles.md)."""

import hashlib
import re
from pathlib import Path

import yaml
from django.test import TestCase, override_settings
from django.urls import reverse

from config.tiles import OPENSTREETMAP, PROXY

ROOT = Path(__file__).resolve().parent.parent
CADDYFILE = (ROOT / "Caddyfile").read_text()
TEMPLATE_FILE = ROOT / "deploy" / "tiles.conf.template"
TEMPLATE = TEMPLATE_FILE.read_text()
MAPS = ("map.js", "shop.js", "shop_form.js", "route.js")


def compose():
    return yaml.safe_load((ROOT / "docker-compose.yml").read_text())["services"]


class Pages(TestCase):
    def map_page(self):
        return self.client.get(reverse("shop_map")).content.decode()

    @override_settings(TILE_PROXY=True)
    def test_on_the_maps_ask_the_site_and_open_nothing_towards_openstreetmap(self):
        page = self.map_page()
        self.assertIn(f'<meta name="tiles" content="{PROXY}">', page)
        self.assertNotIn('rel="preconnect" href="https://tile.openstreetmap.org"', page)

    @override_settings(TILE_PROXY=False)
    def test_off_the_maps_ask_openstreetmap_as_before(self):
        page = self.map_page()
        self.assertIn(f'<meta name="tiles" content="{OPENSTREETMAP}">', page)
        self.assertIn('rel="preconnect" href="https://tile.openstreetmap.org"', page)

    def test_every_map_reads_the_address_and_falls_back_to_openstreetmap(self):
        # A community's base.html without the meta still has its maps, as before
        for name in MAPS:
            script = (ROOT / "static" / name).read_text()
            self.assertIn(
                f'L.tileLayer(document.querySelector("meta[name=tiles]")?.content || "{OPENSTREETMAP}"', script
            )
            self.assertEqual(script.count("tile.openstreetmap.org"), 1, name)

    def test_the_attribution_stays(self):
        for name in MAPS:
            self.assertIn("OpenStreetMap</a> contributors", (ROOT / "static" / name).read_text(), name)


class Caddy(TestCase):
    def test_every_site_sends_the_tiles_after_its_mode_rules_and_it_can_be_turned_off(self):
        self.assertEqual(CADDYFILE.count("\timport tiles-{$TILE_PROXY:on}\n\timport to-web\n"), 2)
        block = CADDYFILE[CADDYFILE.index("(tiles-on) {") : CADDYFILE.index("(tiles-off) {")]
        # Not a handle: the team's pass is a handle of the mode, and handles exclude each other
        self.assertNotRegex(block, r"\n\s*handle ")
        self.assertIn("reverse_proxy @tiles tiles:8080", block)
        # Not another site's free copy of the tiles
        self.assertIn("header Sec-Fetch-Site cross-site", block)
        self.assertIn("respond @tiles_elsewhere 403", block)
        # Nor dozens of lines of the access log for each map
        self.assertIn("log_skip /tiles/*", CADDYFILE[CADDYFILE.index("(access-on) {") :])
        self.assertRegex(CADDYFILE, r"\(tiles-off\) \{\n\}")
        # Nothing of the visitor goes on but the address, which the tiles service keeps only to slow down a flood
        block = CADDYFILE[CADDYFILE.index("(tiles-on) {") : CADDYFILE.index("(tiles-off) {")]
        for header in ("Cookie", "Authorization", "Referer"):
            self.assertIn(f"header_up -{header}", block)
        self.assertEqual(compose()["caddy"]["environment"]["TILE_PROXY"], "${TILE_PROXY:-on}")
        self.assertEqual(compose()["web"]["environment"]["TILE_PROXY"], "${TILE_PROXY:-on}")

    def test_no_address_of_django_is_under_tiles(self):
        from django.urls import get_resolver

        self.assertFalse([p for p in get_resolver().reverse_dict if isinstance(p, str) and p.startswith("tiles")])
        self.assertFalse(any(str(entry.pattern).startswith("tiles") for entry in get_resolver().url_patterns))


class Service(TestCase):
    """What OpenStreetMap's tile usage policy asks of a proxy, in the nginx configuration."""

    def test_the_image_is_pinned_and_locked_down(self):
        tiles = compose()["tiles"]
        self.assertRegex(tiles["image"], r"^nginx:[0-9.]+-alpine@sha256:[0-9a-f]{64}$")
        self.assertTrue(tiles["read_only"])
        self.assertEqual(tiles["cap_drop"], ["ALL"])
        self.assertNotIn("ports", tiles)
        self.assertIn("tiles_cache:/var/cache/tiles", tiles["volumes"])

    def test_it_says_who_it_is(self):
        environment = compose()["tiles"]["environment"]
        self.assertIn("(+${SITE_SCHEME:-https}://${SITE_HOST})", environment["TILE_USER_AGENT"])
        self.assertEqual(environment["TILE_REFERER"], "${TILE_REFERER:-${SITE_SCHEME:-https}://${SITE_HOST}/}")
        self.assertIn('proxy_set_header User-Agent "${TILE_USER_AGENT}";', TEMPLATE)
        self.assertIn('proxy_set_header Referer "${TILE_REFERER}";', TEMPLATE)
        # nothing the visitor's browser sent goes on
        self.assertIn("proxy_pass_request_headers off;", TEMPLATE)

    def test_it_keeps_the_tiles_as_openstreetmap_says_with_limits(self):
        self.assertIn("proxy_cache_revalidate on;", TEMPLATE)
        self.assertIn("proxy_cache_lock on;", TEMPLATE)
        self.assertIn("proxy_cache_valid 200 7d;", TEMPLATE)
        self.assertNotIn("proxy_ignore_headers Cache-Control", TEMPLATE)
        self.assertNotIn("Expires", re.findall(r"proxy_ignore_headers[^;]*;", TEMPLATE)[0])
        self.assertIn("max_size=${TILE_CACHE_SIZE}", TEMPLATE)
        self.assertIn("limit_req zone=tiles_per_visitor", TEMPLATE)
        self.assertIn("limit_req zone=tiles_per_site", TEMPLATE)

    def test_only_the_tiles_openstreetmap_must_send_are_limited(self):
        front, back = TEMPLATE.split("\nserver {")[1:]
        self.assertNotIn("limit_req ", front)
        self.assertIn("proxy_cache tiles;", front)
        self.assertIn("listen 127.0.0.1:8081;", back)
        self.assertIn("limit_req zone=tiles_per_visitor", back)
        self.assertIn("proxy_pass https://$upstream;", back)
        # an IPv6 visitor counts as its /48; no address or one starting with «::» is still counted
        self.assertIn("limit_req_zone $tiles_visitor ", TEMPLATE)
        self.assertIn('\t"" none;', TEMPLATE)
        self.assertIn('"~^::" $http_x_forwarded_for;', TEMPLATE)
        self.assertNotIn("*?)::", TEMPLATE)
        # a tile that does not exist is not asked again at once; Vary would split the cache
        self.assertIn("proxy_cache_valid 400 404 1d;", TEMPLATE)
        self.assertIn("proxy_ignore_headers Set-Cookie Vary;", TEMPLATE)

    def test_of_openstreetmaps_answer_only_the_image_and_its_times_reach_the_browser(self):
        for header in ("Strict-Transport-Security", "Alt-Svc", "NEL", "Report-To", "Set-Cookie", "X-Served-By"):
            self.assertIn(f"proxy_hide_header {header};", TEMPLATE)
        for header in ("Cache-Control", "Expires", "ETag", "Last-Modified", "Content-Type"):
            self.assertNotIn(f"proxy_hide_header {header};", TEMPLATE)
        self.assertIn("error_page 301 302 303 307 308 = @no_tile;", TEMPLATE)
        self.assertNotIn("X-Tile-Cache", TEMPLATE)
        # no body goes to OpenStreetMap
        self.assertEqual(TEMPLATE.count("proxy_pass_request_body off;"), 2)

    def test_a_changed_configuration_recreates_the_service(self):
        # nginx reads it only when it starts: the label changes with the file
        label = compose()["tiles"]["labels"]["bitmentor.tiles-conf"]
        self.assertEqual(label, hashlib.sha256(TEMPLATE_FILE.read_bytes()).hexdigest()[:16])

    def test_the_file_is_in_deploy_which_every_release_sh_copies(self):
        bind = compose()["tiles"]["volumes"][0]
        self.assertEqual(bind["source"], "./deploy/tiles.conf.template")
        self.assertFalse(bind["bind"]["create_host_path"])
        self.assertIn("http://127.0.0.1:8080/tiles/health", compose()["tiles"]["healthcheck"]["test"])

    def test_only_real_tiles_up_to_zoom_19(self):
        location = re.search(r'location ~ "([^"]+)"', TEMPLATE).group(1)
        for path in ("/tiles/0/0/0.png", "/tiles/12/2170/1478.png", "/tiles/19/262143/262143.png"):
            self.assertRegex(path, location)
        for path in (
            "/tiles/20/1/1.png",
            "/tiles/1/1/1.jpg",
            "/tiles/../x",
            "/tiles/a/1/1.png",
            "/tiles/1/1/1.png/x",
            "/tiles/12/02170/1478.png",
            "/tiles/12/2170/001478.png",
            "/tiles/01/1/1.png",
            "/tiles/1/0/0.png\n",
        ):
            self.assertNotRegex(path, location)
