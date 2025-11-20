# meshes/cube_mesh.py

from app.settings import *
from app.meshes.base_mesh import BaseMesh


class CubeMesh(BaseMesh):
    """
    Malla genérica para representar un cubo.
    Se utiliza principalmente para mostrar el marcador de selección de vóxel.
    """

    def __init__(self, app):
        """
        Inicializa la malla del cubo configurando el contexto OpenGL,
        el programa de shaders y el formato del VBO.

        Parámetros:
            app: Instancia principal de la aplicación que contiene
                 el contexto y los programas de shaders.
        """
        super().__init__()
        self.app = app
        self.ctx = self.app.ctx
        self.program = self.app.shader_program.voxel_marker

        self.vbo_format = '2f2 3f2'
        self.attrs = ('in_tex_coord_0', 'in_position',)
        self.vao = self.get_vao()

    @staticmethod
    def get_data(vertices, indices):
        """
        Convierte una lista de vértices y sus índices en un arreglo lineal,
        replicando los vértices según el orden de los triángulos.

        Parámetros:
            vertices: Lista de vértices base.
            indices: Lista de tuplas con los índices que forman triángulos.

        Retorna:
            np.array: Datos de vértices listos para ser enviados al buffer.
        """
        data = [vertices[ind] for triangle in indices for ind in triangle]
        return np.array(data, dtype='float16')

    def get_vertex_data(self):
        """
        Genera los datos de vértices del cubo, incluyendo:
        - Coordenadas de posición para cada triángulo.
        - Coordenadas de textura correspondientes.

        Retorna:
            np.array: Datos combinados de vértices y coordenadas UV.
        """
        # Vértices del cubo (posiciones)
        vertices = [
            (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1),
            (0, 1, 0), (0, 0, 0), (1, 0, 0), (1, 1, 0)
        ]

        # Índices para formar triángulos del cubo
        indices = [
            (0, 2, 3), (0, 1, 2),
            (1, 7, 2), (1, 6, 7),
            (6, 5, 4), (4, 7, 6),
            (3, 4, 5), (3, 5, 0),
            (3, 7, 4), (3, 2, 7),
            (0, 6, 1), (0, 5, 6)
        ]

        vertex_data = self.get_data(vertices, indices)

        # Coordenadas de textura (UV) para cada vértice
        tex_coord_vertices = [(0, 0), (1, 0), (1, 1), (0, 1)]

        tex_coord_indices = [
            (0, 2, 3), (0, 1, 2),
            (0, 2, 3), (0, 1, 2),
            (0, 1, 2), (2, 3, 0),
            (2, 3, 0), (2, 0, 1),
            (0, 2, 3), (0, 1, 2),
            (3, 1, 2), (3, 0, 1),
        ]

        tex_coord_data = self.get_data(tex_coord_vertices, tex_coord_indices)

        # Combinar UV + posiciones
        vertex_data = np.hstack([tex_coord_data, vertex_data])
        return vertex_data
