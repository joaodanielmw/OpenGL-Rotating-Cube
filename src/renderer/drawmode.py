from enum import IntEnum
from OpenGL.GL import GL_TRIANGLES, GL_LINES

class DrawMode(IntEnum):
    LINES = GL_LINES
    TRIANGLES = GL_TRIANGLES