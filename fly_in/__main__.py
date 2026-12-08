import sys
from pathlib import Path

from fly_in.presentation.cli import CLI, CLIConfig


def main() -> None:
    """
    The main entry point for the fly_in application.
    """
    if len(sys.argv) > 2:
        print("Usage: python -m fly_in <maps_path> or python -m fly_in if maps are in the current directory.")
        sys.exit(1)
    elif len(sys.argv) == 2 and Path(sys.argv[1]).is_dir():
        cli = CLI(
            CLIConfig(
                maps_path=Path(sys.argv[1])
            )
        )
        cli.run()
    elif len(sys.argv) == 1:
        cli = CLI()
        cli.run()


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"An error occurred: {e}")
