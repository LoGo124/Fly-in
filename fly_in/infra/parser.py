#from .config import config
# Importing necessary classes from the domain layer like Graph, Zone, Connection
from pathlib import Path
from ..domain.entities import Graph, Zone, Connection
from ..domain.value_objects import ZoneType


class Parser:
    default_colors = {
        "start_hub": "green",
        "end_hub": "red",
        "hub": "blue",
        "drone": "yellow"
        }
    default_max_drones = 1

    def parse_map(map_file: Path) -> Graph:
        """
        Parses the map from the given file.

        Args:
            map_file (str): The path to the map file.
        """
        if not map_file.exists() or not map_file.is_file():
            raise ValueError(f"Invalid map file: {map_file}")

        # Implementation for parsing the map goes here
        with open(map_file, 'r') as file:
            content = file.read()

        Parser._validate_map_file_keys(map_file)

        graph = Graph()
        for line in content.splitlines():
            if not line.strip(": ") or line.startswith("#"):
                continue
            key, value = line.split(": ")
            if key == "nb_drones":
                graph.nb_drones = int(value)
            elif key in ["hub", "start_hub", "end_hub"]:
                Parser._parse_hub(line, graph)
            elif key == "connection":
                Parser._parse_connection(line, graph)
        return graph

    def validate_map(file_path: str | Path) -> bool:
        try:
            Parser.parse_map(file_path)
            return True
        except Exception as e:
            print(f"Error parsing map: {e}")
            return False

    def _validate_map_file_keys(file_path: str | Path) -> bool:
        """
        Validates the map file format.

        Args:
            file_path (str): The path of the map file.

        Returns:
            None
        """
        valid_keys = ["nb_drones", "start_hub", "end_hub", "connection", "hub"]
        used_keys = []

        with open(file_path, "r") as file:
            file_content = file.read()
        for line in file_content.splitlines():
            if not line.strip(": ") or line.startswith("#"):
                continue
            used_keys.append(line.split(": ")[0])
            key = used_keys[-1]
            if key not in valid_keys:
                if key == "start_hub" or key == "end_hub" or key == "nb_drones":
                    raise ValueError(f"Invalid key in map file due duplication: {key}")
                raise ValueError(f"Invalid key in map file: {key}\n Valid keys to add: {valid_keys}")
            elif key == "nb_drones":
                valid_keys.remove("nb_drones")
            elif key == "start_hub":
                valid_keys.remove("start_hub")
            elif key == "end_hub":
                valid_keys.remove("end_hub")
        if len(valid_keys) > 2:
            raise ValueError(f"Missing keys in map file. The following keys are required: ['nb_drones', 'start_hub', 'end_hub', 'connection']")
        return True

    def _parse_hub(line: str, graph: Graph) -> None:
        """
        Parses a hub from the given line.

        Args:
            line (str): The line containing the hub information.

        Returns:
            None
        """
        values = line.rstrip().split(": ")
        key = values[0]
        values = values[1].split(" [")
        params = values[0].rstrip().split(" ")
        extra_params = values[1].rstrip("] ").split(" ")
        name = params[0]
        x = params[1]
        y = params[2]
        zone_type = ZoneType.NORMAL
        color = Parser.default_colors[key]
        max_drones = Parser.default_max_drones
        for extra_param in extra_params:
            if extra_param.startswith("zone="):
                zone_type = ZoneType(extra_param.split("=")[1])
            elif extra_param.startswith("color="):
                color = extra_param.split("=")[1]
            elif extra_param.startswith("max_drones="):
                max_drones = int(extra_param.split("=")[1])
        zone = Zone(
            name=name,
            x=int(x),
            y=int(y),
            zone_type=zone_type,
            color=color,
            max_drones=max_drones
        )
        graph.add_zone(zone)
        if key == "start_hub":
            graph.start = zone
        elif key == "end_hub":
            graph.end = zone

    def _parse_connection(line: str, graph: Graph) -> None:
        """
        Parses a connection from the given line.

        Args:
            line (str): The line containing the connection information.

        Returns:
            None
        """
        values = line.split(" ")
        name_a, name_b = values[1].split("-")
        max_link_capacity = int(values[2].rstrip("[] ").split("=")[1]) if len(values) == 3 else 1
        zone_a = graph.get_zone(name_a)
        zone_b = graph.get_zone(name_b)
        if zone_a is None or zone_b is None:
            raise ValueError(f"Connection refers to non-existent zones: {name_a}, {name_b}")
        zone_a.add_connection(zone_b, max_link_capacity)
        zone_b.add_connection(zone_a, max_link_capacity)
        graph.add_connection(Connection(zone_a, zone_b, max_link_capacity))
