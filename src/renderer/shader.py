from OpenGL.GL import *
from OpenGL.GL.shaders import compileShader, compileProgram
from pathlib import Path
from typing import Self

class Shader:
    def __init__(self, vert : Path | str, frag : Path | str) -> None:
        vs_src = Path(vert).read_text()
        fs_src = Path(frag).read_text()

        vs = compileShader(vs_src, GL_VERTEX_SHADER)
        fs = compileShader(fs_src, GL_FRAGMENT_SHADER)

        self._program = compileProgram(vs, fs)

        glDeleteShader(vs)
        glDeleteShader(fs)

    def __enter__(self) -> Self:
        glUseProgram(self._program)
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        glUseProgram(0)

    def set_uniform1f(self, name : str, v0: float) -> None:
        location = glGetUniformLocation(self._program, name)
        glUniform1f(location, v0)

    def set_uniform2f(self, name : str, v0: float, v1 : float) -> None:
        location = glGetUniformLocation(self._program, name)
        glUniform2f(location, v0, v1)

    def set_uniform3f(self, name : str, v0: float, v1 : float, v2 : float) -> None:
        location = glGetUniformLocation(self._program, name)
        glUniform3f(location, v0, v1, v2)
    
    def set_uniform4f(self, name : str, v0 : float, v1 : float, v2 : float, v3 : float) -> None:
        location = glGetUniformLocation(self._program, name)
        glUniform4f(location, v0, v1, v2, v3)

    def delete(self) -> None:
        glDeleteProgram(self._program)