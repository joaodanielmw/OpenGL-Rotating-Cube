import ctypes
import numpy as np
from OpenGL.GL import *
from .drawmode import DrawMode

class Mesh:
    VERTEX_DATA_COUNT = 3
    STRIDE = VERTEX_DATA_COUNT * 4

    def __init__(self, vertices : np.ndarray, indices : np.ndarray) -> None:
        self._vertices = np.ascontiguousarray(vertices, dtype=np.float32)
        self._indices = np.ascontiguousarray(indices, dtype=np.uint32)
        
        self._vao = glGenVertexArrays(1)
        self._ebo = glGenBuffers(1)
        self._vbo = glGenBuffers(1)

        glBindVertexArray(self._vao)

        glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, self._ebo)
        glBufferData(GL_ELEMENT_ARRAY_BUFFER, self._indices.nbytes, self._indices, GL_STATIC_DRAW)

        glBindBuffer(GL_ARRAY_BUFFER, self._vbo)
        glBufferData(GL_ARRAY_BUFFER, self._vertices.nbytes, self._vertices, GL_STATIC_DRAW)

        # a_VertCoord
        glVertexAttribPointer(0, self.VERTEX_DATA_COUNT, GL_FLOAT, GL_FALSE, self.STRIDE, ctypes.c_void_p(0))
        glEnableVertexAttribArray(0)

        glBindVertexArray(0)

    def render(self, mode : int) -> None:
        glBindVertexArray(self._vao)
        glDrawElements(mode, self._indices.size, GL_UNSIGNED_INT, ctypes.c_void_p(0))
        glBindVertexArray(0)

    def delete(self) -> None: 
        glDeleteBuffers(2, [self._ebo, self._vbo])
        glDeleteVertexArrays(1, [self._vao])