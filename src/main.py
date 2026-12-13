import glfw
import numpy as np
from OpenGL.GL import *
from renderer import Mesh, DrawMode, Shader
from pathlib import Path

def main() -> None:
    glfw.init()
    glfw.window_hint(glfw.RESIZABLE, glfw.FALSE)
    glfw.window_hint(glfw.DEPTH_BITS, 24)

    window = glfw.create_window(600, 600, "Cube", None, None)
    glfw.make_context_current(window)
    glClearColor(0.0, 0.0, 0.0, 1.0)
    glEnable(GL_DEPTH_TEST)
    glDepthFunc(GL_LESS)

    vertices = np.array([
        # X     Y     Z
        -0.5,  0.5,  0.5, # 0
        -0.5, -0.5,  0.5, # 1
         0.5,  0.5,  0.5, # 2
         0.5, -0.5,  0.5, # 3

        -0.5,  0.5, -0.5, # 4
        -0.5, -0.5, -0.5, # 5
         0.5,  0.5, -0.5, # 6
         0.5, -0.5, -0.5  # 7
    ], dtype=np.float32)

    indices = np.array([
        0, 1, 2, 
        1, 2, 3,

        4, 5, 6,
        5, 6, 7,

        4, 5, 0,
        5, 0, 1,

        6, 7, 2,
        7, 2, 3,

        4, 0, 6,
        0, 6, 2,

        5, 1, 7,
        1, 7, 3
    ], dtype=np.uint32)

    mesh = Mesh(vertices, indices)

    SHADER_PATH = Path(__file__).resolve().parent.parent / "shaders"
    shader = Shader(SHADER_PATH / "shader.vert", SHADER_PATH / "shader.frag")

    while not glfw.window_should_close(window):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        with shader as sh:
            sh.set_uniform1f("u_Time", glfw.get_time())
            mesh.render(DrawMode.TRIANGLES)

        glfw.poll_events()
        glfw.swap_buffers(window)

    mesh.delete()
    shader.delete()
    glfw.terminate()

if __name__ == "__main__":
    main()