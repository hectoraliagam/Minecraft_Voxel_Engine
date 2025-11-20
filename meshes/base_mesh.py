# meshes/base_mesh.py

import numpy as np


class BaseMesh:
    """
    Clase base para la creación de mallas (meshes) utilizadas en el renderizado.
    Proporciona la estructura común para manejar el contexto OpenGL, shaders,
    buffers y el VAO necesario para dibujar la geometría.
    """

    def __init__(self):
        """
        Inicializa los atributos esenciales para la configuración de la malla.
        Los valores concretos deben ser definidos por las clases hijas.
        """
        # Contexto de OpenGL donde se ejecutará el renderizado.
        self.ctx = None
        # Programa shader utilizado para renderizar la malla.
        self.program = None
        # Formato del VBO (ejemplo: "3f 3f").
        self.vbo_format = None
        # Lista de atributos que coinciden con el formato (ej: "in_position", "in_color").
        self.attrs: tuple[str, ...] = None
        # Vertex Array Object que contiene la configuración final del mesh.
        self.vao = None

    def get_vertex_data(self) -> np.array: 
        """
        Debe ser implementado por las clases hijas.
        Retorna el arreglo de vértices que define la geometría de la malla.

        Returns:
            np.array: Datos binarios de la malla (vértices).
        """
        ...

    def get_vao(self):
        """
        Construye el VAO (Vertex Array Object) utilizando el contexto,
        el shader y los datos de vértice proporcionados por get_vertex_data().

        Returns:
            Objeto VAO listo para su uso en renderizado.
        """
        vertex_data = self.get_vertex_data()
        vbo = self.ctx.buffer(vertex_data)
        vao = self.ctx.vertex_array(
            self.program, [(vbo, self.vbo_format, *self.attrs)], skip_errors=True
        )
        return vao

    def render(self):
        """
        Renderiza la malla utilizando el VAO previamente generado.
        """
        self.vao.render()
