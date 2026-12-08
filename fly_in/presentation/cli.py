from dataclasses import dataclass
from pathlib import Path
import os
import sys
import questionary

from ..infra.parser import Parser
from ..domain.entities import Graph


@dataclass(frozen=True)
class CLIConfig:
    maps_path: Path = Path("./maps")


class CLI:
    """The command-line interface for the Fly-in application."""
    def __init__(self, config: CLIConfig = CLIConfig()):
        self.config = config
        self.actual_dir = Path(config.maps_path)
        self.options: dict[str, Path | str] = {}
        self.maps: dict[str, Graph] = {}
        self._update_options()

    def _update_options(self):
        self.options = {}
        for file in os.listdir(self.actual_dir):
            if Path(self.actual_dir, file).is_dir():
                self.options[file] = Path(self.actual_dir, file)
            elif file.endswith((".txt", ".map")) and Parser.validate_map(Path(self.actual_dir, file)):
                self.options[file] = Path(self.actual_dir, file)
                self.maps[Path(self.actual_dir, file)] = Parser.parse_map(Path(self.actual_dir, file))
                # SIMULATION EXECUTION ------------------------------------------------------------------------------
        if self.actual_dir != self.config.maps_path:
            self.options["Go Back ↩"] = "back"
        else:
            self.options["✖ Exit ✖"] = "exit"

    def run(self):
        print("Welcome to the Fly-in CLI!")
        while True:
            entry = questionary.select(
                "Select a map",
                choices=self.options
            ).ask()
            print(entry)
            option = self.options[entry]
            if option == "exit":
                sys.exit(0)
            elif isinstance(option, Path) and option.is_dir():
                self.actual_dir = option
                self._update_options()
            elif isinstance(option, Path) and Parser.validate_map(option):
                self.maps[option] = Parser.parse_map(option)
            elif option == "back":
                self.actual_dir = self.actual_dir.parent
                self._update_options()
            else:
                print("Invalid option. Please try again.")


class MapSelector:
    """Manages discovery and selection of map files organized in directories.

    Attributes:
        maps_dir: Path to the root directory containing map folders.
        maps: Dictionary mapping folder names to lists of map files.
    """
    maps_dir: str
    maps: dict[str, list[str]]

    back_option: str = 'Go Back ↩'
    quit_option: str = '✖ Exit ✖'

    def __init__(self, maps_dir: str) -> None:
        """Initialize the map selector with a directory path.

        Args:
            maps_dir: Path to the directory containing map folders.
        """
        self.maps_dir = maps_dir
        self.maps = {}
        self._safe_load_maps()

    def _load_maps(self) -> None:
        """Load all map files from the maps directory.

        Scans the maps directory for subdirectories and collects all .txt files
        within them, organizing them by folder.
        """
        folders: list[str] = [
            f
            for f in os.listdir(self.maps_dir)
            if os.path.isdir(os.path.join(self.maps_dir, f))
        ]
        for folder in folders:
            for file in os.listdir(os.path.join(self.maps_dir, folder)):
                if file.endswith('.txt'):
                    if folder not in self.maps:
                        self.maps[folder] = []
                    self.maps[folder].append(file)
            self.maps[folder].sort()

    def _safe_load_maps(self) -> None:
        """Safely load maps with error handling.

        Raises:
            ValueError: If there's an error loading maps from the directory.
        """
        try:
            self._load_maps()
        except Exception as e:
            raise ValueError(
                f'Error loading maps from directory {self.maps_dir!r}: {e}'
            )

    def ask(self) -> str:
        """Interactively prompt user to select a map file.

        Returns:
            The full path to the selected map file.

        Raises:
            ValueError: If no maps are found or selection is cancelled.
        """
        selected: str | None = None
        file: str | None = None

        priority_last: set[str] = {'customs'}

        folders: list[str] = sorted(
            self.maps.keys(),
            key=lambda x: (x in priority_last, x)
        )
        if not folders:
            raise ValueError(
                f'No map files were found under {self.maps_dir!r}.'
            )

        while True:
            selected = questionary.select(
                'Pick a folder',
                choices=[*folders, self.quit_option],
            ).ask()

            if selected is None:
                raise ValueError(
                    'Folder selection was cancelled or unavailable.'
                )
            if selected == self.quit_option:
                sys.exit(0)

            file = questionary.select(
                'Pick a map',
                choices=[*self.maps[selected], self.back_option],
            ).ask()

            if file is None:
                raise ValueError('Map selection was cancelled or unavailable.')
            if file == self.back_option:
                continue

            return os.path.join(self.maps_dir, selected, file)