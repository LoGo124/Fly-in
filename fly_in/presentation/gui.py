"""
Grafical user interface
"""
from dataclasses import dataclass
import pyray as pr


from ..domain.entities import Graph


@dataclass(frozen=True)
class GUIConfig:
    window_width: int = 1280
    window_height: int = 720
    default_simulation_speed: float = 1.0  # Turnos por segundo


class GUI:
    def __init__(self, config: GUIConfig = GUIConfig()):
        self.config = config
        self.camera = pr.Camera3D()

    def run(self, graph: Graph, solution):
        pr.init_window(self.config.window_width, self.config.window_height, "Fly-in")

        while not pr.window_should_close():
            pr.begin_drawing()
            pr.clear_background(pr.SKYBLUE)


# -----------------------------------------------------------------------------------------------


"""


def input(key):
    if key == 'escape':
        sys.exit()
    if key == 'space':
        for sphere in urs.spheres:
            sphere.color = urs.color.white


def update():
    update_camera()


def update_camera():    # Rotate all the cubes every time update is called
    camera_speed = 1
    if urs.held_keys['shift']:                     # If shift is pressed
        camera_speed = 10
    if urs.held_keys['w']:                          # If q is pressed
        urs.camera.position += (0, time.dt * camera_speed, 0)
    if urs.held_keys['a']:                          # If a is pressed
        urs.camera.position += (-time.dt * camera_speed, 0, 0)      # move down vertically
    if urs.held_keys['s']:                          # If s is pressed
        urs.camera.position += (0, -time.dt * camera_speed, 0)
    if urs.held_keys['d']:                          # If d is pressed
        urs.camera.position += (time.dt * camera_speed, 0, 0)      # move down vertically

def test_gui(graph) -> None:
    urs.texoffset = 0.0                         # define a variable that will keep the texture offset
    urs.texoffset2 = 0.0                        # define a variable that will keep the texture offset

    urs.app = urs.Ursina()

    urs.window.title = 'Fly-in'                 # The window title
    urs.window.borderless = False               # Show a border
    urs.window.fullscreen = False               # Go Fullscreen
    #urs.window.exit_button.visible = False      # Show the in-game red X that loses the window
    urs.window.fps_counter.enabled = True       # Show the FPS (Frames per second) counter

    urs.spheres = []                              # Create the list
    for zone in graph.zones:
        # Create a sphere for each zone
        sphere_color = urs.color.green if zone == graph.start else urs.color.red if zone == graph.end else urs.color.blue
        newsphere = urs.Entity(model='sphere', color=sphere_color, scale=(1, 1, 1), position=((zone.x * 2) - 3, (zone.y * 2), 0))
        urs.spheres.append(newsphere)

    urs.Text.size = 0.02
    urs.Text.default_resolution = 1080 * urs.Text.size
    urs.editor = urs.EditorCamera()
    urs.info = urs.Text(text="A powerful waterfall roaring on the mountains")
    urs.info.x = -0.5
    urs.info.y = 0.4
    urs.info.background = True
    urs.info.visible = True                    # Do not show this text

    urs.app.run()                               # opens a window and starts the game.


"""
