# world.py

from app.settings import *
from app.world_objects.chunk import Chunk
from app.voxel_handler import VoxelHandler


class World:
    """
    Representa el mundo completo del juego, compuesto por múltiples chunks y su
    respectiva información de vóxeles. Gestiona la construcción inicial, la
    actualización lógica y el renderizado de todos los elementos del mundo.

    Atributos:
        app: Referencia a la aplicación principal.
        chunks: Lista que contiene todos los chunks del mundo. Su tamaño está
            determinado por WORLD_VOL.
        voxels: Arreglo 2D que almacena los vóxeles de cada chunk.
        voxel_handler: Manejador encargado de la interacción con vóxeles.
    """

    def __init__(self, app):
        """
        Inicializa el mundo creando los contenedores de chunks y vóxeles,
        construyendo su geometría y configurando el manejador de vóxeles.

        Args:
            app: Instancia principal de la aplicación.
        """
        self.app = app
        self.chunks = [None for _ in range(WORLD_VOL)]
        self.voxels = np.empty([WORLD_VOL, CHUNK_VOL], dtype='uint8')
        self.build_chunks()
        self.build_chunk_mesh()
        self.voxel_handler = VoxelHandler(self)

    def update(self):
        """
        Actualiza la lógica del mundo, delegando la interacción con vóxeles
        al VoxelHandler.
        """
        self.voxel_handler.update()

    def build_chunks(self):
        """
        Construye todos los chunks del mundo en base a las dimensiones definidas
        en settings. También inicializa su información de vóxeles y mantiene
        punteros sincronizados hacia el arreglo global de vóxeles.
        """
        for x in range(WORLD_W):
            for y in range(WORLD_H):
                for z in range(WORLD_D):
                    chunk = Chunk(self, position=(x, y, z))

                    chunk_index = x + WORLD_W * z + WORLD_AREA * y
                    self.chunks[chunk_index] = chunk

                    # put the chunk voxels in a separate array
                    self.voxels[chunk_index] = chunk.build_voxels()

                    # get pointer to voxels
                    chunk.voxels = self.voxels[chunk_index]

    def build_chunk_mesh(self):
        """
        Construye la malla de todos los chunks, preparada para el renderizado.
        """
        for chunk in self.chunks:
            chunk.build_mesh()

    def render(self):
        """
        Renderiza todos los chunks visibles del mundo.
        """
        for chunk in self.chunks:
            chunk.render()
