# meshes/cloud_mesh.py

from app.settings import *
from app.meshes.base_mesh import BaseMesh
from app.noise import *


class CloudMesh(BaseMesh):
    """
    Genera y renderiza la malla de nubes del mundo.
    Utiliza ruido 2D para determinar la distribución de nubes
    y optimiza la malla unificando quads contiguos.
    """

    def __init__(self, app):
        """
        Inicializa la malla de nubes asignando el contexto OpenGL,
        el programa de shaders correspondiente y construyendo el VAO.

        Parámetros:
            app: Instancia principal de la aplicación que contiene
                 el contexto y los shaders.
        """
        super().__init__()
        self.app = app

        self.ctx = self.app.ctx
        self.program = self.app.shader_program.clouds
        self.vbo_format = '3u2'
        self.attrs = ('in_position',)
        self.vao = self.get_vao()

    def get_vertex_data(self):
        """
        Genera los datos de vértices para la malla de nubes.

        - Crea un arreglo base para la distribución de nubes.
        - Aplica ruido para determinar dónde aparecen nubes.
        - Construye la malla unificando quads continuos.

        Retorna:
            np.array: Datos listos para ser enviados al buffer de vértices.
        """
        cloud_data = np.zeros(WORLD_AREA * CHUNK_SIZE ** 2, dtype='uint8')
        self.gen_clouds(cloud_data)

        return self.build_mesh(cloud_data)

    @staticmethod
    @njit
    def gen_clouds(cloud_data):
        """
        Genera el mapa de nubes utilizando ruido 2D.

        Parámetros:
            cloud_data: Arreglo 1D donde se marcarán las posiciones
                        que contienen nubes.
        """
        for x in range(WORLD_W * CHUNK_SIZE):
            for z in range(WORLD_D * CHUNK_SIZE):

                # Se descarta la nube si el valor del ruido no supera el umbral.
                if noise2(0.13 * x, 0.13 * z) < 0.2:
                    continue

                cloud_data[x + WORLD_W * CHUNK_SIZE * z] = 1

    @staticmethod
    @njit
    def build_mesh(cloud_data):
        """
        Construye la malla de nubes formando quads grandes cuando es posible.

        Utiliza una técnica de "quad merging" para unir nubes contiguas en X y Z,
        reduciendo la cantidad de vértices y mejorando la eficiencia.

        Parámetros:
            cloud_data: Mapa 1D de nubes ya generado.

        Retorna:
            np.array: Malla final de nubes con vértices empaquetados.
        """
        mesh = np.empty(WORLD_AREA * CHUNK_AREA * 6 * 3, dtype='uint16')
        index = 0
        width = WORLD_W * CHUNK_SIZE
        depth = WORLD_D * CHUNK_SIZE

        y = CLOUD_HEIGHT
        visited = set()

        for z in range(depth):
            for x in range(width):

                idx = x + width * z
                if not cloud_data[idx] or idx in visited:
                    continue

                # Escanea continuidad horizontal (X)
                x_count = 1
                idx = (x + x_count) + width * z
                while x + x_count < width and cloud_data[idx] and idx not in visited:
                    x_count += 1
                    idx = (x + x_count) + width * z

                # Escanea continuidad vertical (Z)
                z_count_list = []
                for ix in range(x_count):
                    z_count = 1
                    idx = (x + ix) + width * (z + z_count)
                    while (z + z_count) < depth and cloud_data[idx] and idx not in visited:
                        z_count += 1
                        idx = (x + ix) + width * (z + z_count)
                    z_count_list.append(z_count)

                # Escoge la altura mínima para formar un quad rectangular grande
                z_count = min(z_count_list) if z_count_list else 1

                # Marca los quads visitados
                for ix in range(x_count):
                    for iz in range(z_count):
                        visited.add((x + ix) + width * (z + iz))

                # Genera los 6 vértices del quad
                v0 = x, y, z
                v1 = x + x_count, y, z + z_count
                v2 = x + x_count, y, z
                v3 = x, y, z + z_count

                for vertex in (v0, v1, v2, v0, v3, v1):
                    for attr in vertex:
                        mesh[index] = attr
                        index += 1

        mesh = mesh[:index + 1]
        return mesh
