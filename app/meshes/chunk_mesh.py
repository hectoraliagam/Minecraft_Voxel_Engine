# meshes/chunk_mesh.py

from app.meshes.base_mesh import BaseMesh
from app.meshes.chunk_mesh_builder import build_chunk_mesh


class ChunkMesh(BaseMesh):
    """
    Representa la malla generada para un chunk específico.
    Hereda de `BaseMesh` y construye el VAO a partir de los datos
    de vértices generados para los vóxeles del chunk.
    """

    def __init__(self, chunk):
        """
        Inicializa la malla del chunk.

        Parámetros:
            chunk: Instancia del objeto `Chunk` al que pertenece esta malla.

        Asigna el contexto OpenGL, el shader program correspondiente,
        el formato del VBO, atributos y construye el VAO inicial.
        """
        super().__init__()
        self.app = chunk.app
        self.chunk = chunk
        self.ctx = self.app.ctx
        self.program = self.app.shader_program.chunk

        self.vbo_format = '1u4'
        self.format_size = sum(int(fmt[:1]) for fmt in self.vbo_format.split())
        self.attrs = ('packed_data',)
        self.vao = self.get_vao()

    def rebuild(self):
        """
        Reconstruye el VAO del chunk.
        Útil cuando se modifica la estructura de los vóxeles y
        es necesario regenerar la malla.
        """
        self.vao = self.get_vao()

    def get_vertex_data(self):
        """
        Genera y retorna los datos de vértices empaquetados para la malla del chunk.

        Utiliza `build_chunk_mesh` para construir la geometría final
        basada en los vóxeles del chunk y del mundo.

        Retorna:
            np.array: Arreglo con los vértices empaquetados para el renderizado.
        """
        mesh = build_chunk_mesh(
            chunk_voxels=self.chunk.voxels,
            format_size=self.format_size,
            chunk_pos=self.chunk.position,
            world_voxels=self.chunk.world.voxels
        )
        return mesh
