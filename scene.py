# scene.py

from settings import *
import moderngl as mgl
from world import World
from world_objects.voxel_marker import VoxelMarker
from world_objects.water import Water
from world_objects.clouds import Clouds


class Scene:
    """
    Gestiona todos los elementos visibles del mundo: chunks, agua,
    nubes y el marcador de selección de voxeles.
    """

    def __init__(self, app):
        """Inicializa los objetos principales de la escena utilizando la aplicación."""
        self.app = app
        self.world = World(self.app)
        self.voxel_marker = VoxelMarker(self.world.voxel_handler)
        self.water = Water(app)
        self.clouds = Clouds(app)

    def update(self):
        """Actualiza el mundo, el marcador de voxeles y las nubes."""
        self.world.update()
        self.voxel_marker.update()
        self.clouds.update()

    def render(self):
        """
        Renderiza los chunks, luego los elementos que requieren desactivar el cull face
        (nubes y agua) y finalmente el marcador de voxel seleccionado.
        """
        # chunks rendering
        self.world.render()

        # rendering without cull face
        self.app.ctx.disable(mgl.CULL_FACE)
        self.clouds.render()
        self.water.render()
        self.app.ctx.enable(mgl.CULL_FACE)

        # voxel selection
        self.voxel_marker.render()
