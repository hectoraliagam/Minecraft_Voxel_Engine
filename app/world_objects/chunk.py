# world_objects/chunk.py

from app.settings import *
from app.meshes.chunk_mesh import ChunkMesh
import random
from app.terrain_gen import *


class Chunk:
    """
    Representa un chunk del mundo, encargado de almacenar sus vóxeles,
    generar su terreno, construir su malla y renderizarse si es visible.
    """

    def __init__(self, world, position):
        """
        Inicializa un chunk asignándole su mundo, posición y matrices base.

        Args:
            world: Instancia del mundo que contiene este chunk.
            position: Coordenadas del chunk dentro del mundo.
        """
        self.app = world.app
        self.world = world
        self.position = position
        self.m_model = self.get_model_matrix()
        self.voxels: np.array = None
        self.mesh: ChunkMesh = None
        self.is_empty = True

        self.center = (glm.vec3(self.position) + 0.5) * CHUNK_SIZE
        self.is_on_frustum = self.app.player.frustum.is_on_frustum

    def get_model_matrix(self):
        """
        Genera la matriz de modelo del chunk según su posición en el mundo.

        Returns:
            Matriz 4x4 de transformación.
        """
        m_model = glm.translate(glm.mat4(), glm.vec3(self.position) * CHUNK_SIZE)
        return m_model

    def set_uniform(self):
        """
        Envía la matriz de modelo al programa del shader del mesh del chunk.
        """
        self.mesh.program['m_model'].write(self.m_model)

    def build_mesh(self):
        """
        Construye la malla gráfica del chunk.
        """
        self.mesh = ChunkMesh(self)

    def render(self):
        """
        Renderiza el chunk si contiene vóxeles y está dentro del frustum.
        """
        if not self.is_empty and self.is_on_frustum(self):
            self.set_uniform()
            self.mesh.render()

    def build_voxels(self):
        """
        Genera los vóxeles del chunk utilizando una función de terreno.

        Returns:
            Arreglo 1D con los valores de vóxeles generados.
        """
        voxels = np.zeros(CHUNK_VOL, dtype='uint8')

        cx, cy, cz = glm.ivec3(self.position) * CHUNK_SIZE
        self.generate_terrain(voxels, cx, cy, cz)

        if np.any(voxels):
            self.is_empty = False
        return voxels

    @staticmethod
    @njit
    def generate_terrain(voxels, cx, cy, cz):
        """
        Función optimizada que genera la altura del terreno en cada celda
        del chunk y asigna el ID de vóxel correspondiente.

        Args:
            voxels: Arreglo donde se almacenan los IDs de vóxeles.
            cx, cy, cz: Coordenadas globales del chunk.
        """
        for x in range(CHUNK_SIZE):
            wx = x + cx
            for z in range(CHUNK_SIZE):
                wz = z + cz
                world_height = get_height(wx, wz)
                local_height = min(world_height - cy, CHUNK_SIZE)

                for y in range(local_height):
                    wy = y + cy
                    set_voxel_id(voxels, x, y, z, wx, wy, wz, world_height)
