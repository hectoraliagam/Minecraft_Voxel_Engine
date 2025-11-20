# world_objects/water.py

from app.meshes.quad_mesh import QuadMesh
from app.settings import *


class Water:
    """
    Representa la superficie de agua del mundo.
    """

    def __init__(self, app):
        """
        Inicializa la malla plana utilizada como agua.

        Args:
            app: Instancia principal de la aplicación.
        """
        self.app = app
        self.mesh = QuadMesh(app)

    def render(self):
        """
        Renderiza la superficie de agua.
        """
        self.mesh.render()
