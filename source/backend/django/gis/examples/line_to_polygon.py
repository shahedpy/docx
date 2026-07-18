import math

from django.contrib.gis.geos import Polygon


def line_to_polygon(line, width=0.0001):
    coords = list(line.coords)

    if len(coords) < 2:
        return None

    if len(coords) == 2:
        p1, p2 = coords
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        length = math.hypot(dx, dy)

        if length == 0:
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
        ring = coords + list(reversed(coords[1:-1]))

    if ring[0] != ring[-1]:
        ring.append(ring[0])

    try:
        return Polygon(ring)
    except Exception:
        return None
