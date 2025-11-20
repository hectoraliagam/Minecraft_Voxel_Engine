# world_objects/voxel_marker.py

from app.settings import *
from app.meshes.cube_mesh import CubeMesh


class VoxelMarker:
    """
    Representa el marcador visual que indica el vóxel seleccionado por el jugador.
    """

    def __init__(self, voxel_handler):
        """
        Inicializa el marcador tomando como referencia al manejador de vóxeles.

        Args:
            voxel_handler: Controlador encargado de la interacción con vóxeles.
        """
        self.app = voxel_handler.app
        self.handler = voxel_handler
        self.position = glm.vec3(0)
        self.m_model = self.get_model_matrix()
        self.mesh = CubeMesh(self.app)

    def update(self):
        """
        Actualiza la posición del marcador según el vóxel detectado.
        """
        if self.handler.voxel_id:
            if self.handler.interaction_mode:
                self.position = self.handler.voxel_world_pos + self.handler.voxel_normal
            else:
                self.position = self.handler.voxel_world_pos

    def set_uniform(self):
        """
        Envía al shader el modo de interacción y la matriz de modelo actual.
        """
        self.mesh.program['mode_id'] = self.handler.interaction_mode
        self.mesh.program['m_model'].write(self.get_model_matrix())

    def get_model_matrix(self):
        """
        Genera la matriz modelo según la posición del marcador.

        Returns:
            Matriz 4x4 de transformación.
        """
        m_model = glm.translate(glm.mat4(), glm.vec3(self.position))
        return m_model

    def render(self):
        """
        Renderiza el marcador solo si existe un vóxel seleccionado.
        """
        if self.handler.voxel_id:
            self.set_uniform()
            self.mesh.render()
