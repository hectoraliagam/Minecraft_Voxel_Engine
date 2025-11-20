# world_objects/clouds.py

from app.settings import *
from app.meshes.cloud_mesh import CloudMesh


class Clouds:
    """
    Gestiona la malla y animación de las nubes del mundo.
    """

    def __init__(self, app):
        """
        Inicializa la malla de nubes.

        Args:
            app: Instancia principal de la aplicación.
        """
        self.app = app
        self.mesh = CloudMesh(app)

    def update(self):
        """
        Actualiza el tiempo del shader para animar el movimiento de las nubes.
        """
        self.mesh.program['u_time'] = self.app.time

    def render(self):
        """
        Renderiza la capa de nubes.
        """
        self.mesh.render()
