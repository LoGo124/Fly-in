from fly_in.domain.value_objects import ZoneType


class Zone:
    """Represents a zone (node) in the drone routing network."""

    def __init__(
        self,
        name: str,
        x: int,
        y: int,
        zone_type: ZoneType = ZoneType.NORMAL,
        color: str = "none",
        max_drones: int = 1,
    ) -> None:
        self.name = name
        self.x = x
        self.y = y
        self.zone_type = zone_type
        self.color = color
        self.max_drones = max_drones
        self.connections: dict[Zone, int] = {}
        

    def add_connection(self, zone: Zone, max_link_capacity: int = 1) -> None:
        """Add a connection to this zone."""
        self.connections[zone] = max_link_capacity

    @property
    def neighbours(self) -> list[Zone]:
        """Return a list of neighboring zones."""
        return list(self.connections.keys())
