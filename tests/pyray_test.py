import pyray as pr

def main():
    pr.init_window(800, 800, "Game")
    camera = pr.Camera3D()
    map_size = 10

    while not pr.window_should_close():
        pr.begin_drawing()
        pr.clear_background(pr.SKYBLUE)
        pr.begin_mode_3d(camera)
        pr.draw_grid(map_size*10, 0.2)
        pr.draw_circle_3d(pr.Vector3(10, 10, 10), 10, pr.Vector3(100,100,100), 0, pr.RED)
        pr.end_mode_3d()
        pr.draw_text("Hello, 3D!", 100, 100, 20, pr.WHITE)
        pr.end_drawing()

    pr.close_window()

main()
