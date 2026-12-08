from enum import Enum


class ZoneType(Enum):
    """Enumeration for different types of zones normal, blocked, restricted, priority."""
    NORMAL = "normal"
    BLOCKED = "blocked"
    RESTRICTED = "restricted"
    PRIORITY = "priority"

    def cost(self) -> int:
        """Return the movement cost for this zone type."""
        costs = {
            ZoneType.NORMAL: 1,
            ZoneType.PRIORITY: 1,
            ZoneType.RESTRICTED: 2,
            ZoneType.BLOCKED: 999,
        }
        return costs[self]


class Coordinate:
    """Class representing a coordinate with x and y values."""

    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y
