"""Back walls: a house needs them behind it, and a wall only goes where a tile or a wall stands beside it."""
from support import cell, wall

WOOD_WALL = 4          # the wall a Wood Wall item places (its place_wall in /state)
BAG = [("Wood Wall", 99, 0)]


def walls(cells):
    return ({"kind": "change", "walls": [(*cell(x, y), WOOD_WALL) for x, y in cells], "limit_ticks": 1800},
            lambda a, b: all(wall(b, cell(x, y)) == WOOD_WALL for x, y in cells))


ROOM = [(x, y) for x in range(41, 47) for y in range(56, 60)]
PATCH = [(x, y) for x in range(41, 45) for y in range(55, 59)]
EPISODES = {
    "room_walls": {"text": "Walk into a dirt room through its doorway and fill its back with wood walls.",
                   "feet": (32, 59), "bag": BAG,
                   "terrain": [(40, 55, 47, 55, "#"), (40, 56, 40, 56, "#"), (47, 56, 47, 59, "#")],
                   "goals": lambda: [walls(ROOM)]},
    "wall_from_post": {"text": "Grow a patch of wood walls out from a single dirt post, each beside the last.",
                       "feet": (34, 59), "bag": BAG, "terrain": [(40, 54, 40, 59, "#")],
                       "goals": lambda: [walls(PATCH)]},
}
