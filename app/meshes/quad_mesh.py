# meshes/quad_mesh.py

from app.settings import *
from app.meshes.base_mesh import BaseMesh


class QuadMesh(BaseMesh):
    """Mesh para representar un quad (generalmente utilizado para superficies planas
    como agua). Construye un VAO con coordenadas de textura y posiciones de vértices
    en formato compacto.
    """

    def __init__(self, app):
        """
        Inicializa el mesh del quad.

        Parámetros:
            app: Instancia principal de la aplicación, que provee el contexto gráfico
                 y los programas de shaders necesarios.

        Atributos configurados:
            ctx: contexto de render.
            program: shader utilizado para renderizar el agua.
            vbo_format: formato del buffer de vértices (coordenadas de textura + posición).
            attrs: nombres de los atributos utilizados por el shader.
            vao: Vertex Array Object generado automáticamente.
        """
        super().__init__()
        self.app = app

        self.ctx = self.app.ctx
        self.program = self.app.shader_program.water
        self.vbo_format = '2u1 3u1'
        self.attrs = ('in_tex_coord', 'in_position')
        self.vao = self.get_vao()

    def get_vertex_data(self):
        """
        Genera los datos de vértices del quad.

        El quad está formado por dos triángulos que cubren un área 1x1 en el eje XZ.
        Se crean los vértices y las coordenadas de textura correspondientes, y luego
        se combinan en un único arreglo final.

        Returns:
            np.ndarray: Arreglo con coordenadas de textura y posiciones de vértices,
                        listo para cargar al VBO.
        """
        vertices = np.array([
            (0, 0, 0), (1, 0, 1), (1, 0, 0),
            (0, 0, 0), (0, 0, 1), (1, 0, 1)
        ], dtype='uint8')

        tex_coords = np.array([
            (0, 0), (1, 1), (1, 0),
            (0, 0), (0, 1), (1, 1)
        ], dtype='uint8')

        vertex_data = np.hstack([tex_coords, vertices])
        return vertex_data
