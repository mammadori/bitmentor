"""Where the maps take their tiles from (docs/features/map-tiles.md).

With TILE_PROXY on the site serves them itself, from the cache of the `tiles` service: the visitor's browser talks only
to the site. base.html writes the address in <meta name="tiles">, which every map of the software (and of a community's
theme) reads; without it, a map falls back to OpenStreetMap as before.
"""

from django.conf import settings

OPENSTREETMAP = "https://tile.openstreetmap.org/{z}/{x}/{y}.png"
PROXY = "/tiles/{z}/{x}/{y}.png"


def url():
    """The address of a tile, with Leaflet's {z}, {x} and {y}."""
    return PROXY if settings.TILE_PROXY else OPENSTREETMAP


def context(request):
    """`tiles` for the templates: the address of a tile and whether the site serves them itself."""
    return {"tiles": {"url": url(), "proxy": settings.TILE_PROXY}}
