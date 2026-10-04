import math

from django.contrib.gis.geos import LineString, Polygon


def line_to_polygon(line, width=0.0001):
    """Close a 2D boundary, or give a two-point segment a rectangular width.

    Return None for unsupported, degenerate, or self-intersecting geometry.
    Width uses the input coordinate units; preserve the input SRID.
    """
    if not isinstance(line, LineString):
        return None
    coords = list(line.coords)

    if len(coords) < 2 or any(
        len(point) != 2 or not all(math.isfinite(value) for value in point)
        for point in coords
    ):
        return None

    if len(coords) == 2:
        p1, p2 = coords
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        length = math.hypot(dx, dy)

        if length == 0 or not math.isfinite(width) or width <= 0:
            return None

        ux, uy = dx / length, dy / length
        px, py = -uy, ux
        offset = width / 2
        ring = [
            (p1[0] + px * offset, p1[1] + py * offset),
            (p2[0] + px * offset, p2[1] + py * offset),
            (p2[0] - px * offset, p2[1] - py * offset),
            (p1[0] - px * offset, p1[1] - py * offset),
            (p1[0] + px * offset, p1[1] + py * offset),
        ]
    else:
        if len(set(coords)) < 3:
            return None
        ring = coords.copy()

    if ring[0] != ring[-1]:
        ring.append(ring[0])

    polygon = Polygon(ring, srid=line.srid)
    return polygon if polygon.valid and not polygon.empty and polygon.area > 0 else None
