# camera.py

from app.settings import *
from app.frustum import Frustum


class Camera:
    """
    Cámara 3D responsable de calcular matrices de proyección y vista,
    así como de actualizar orientación, posición y frustum.
    """

    def __init__(self, position, yaw, pitch):
        """Inicializa la cámara con posición, yaw y pitch iniciales."""
        self.position = glm.vec3(position)
        self.yaw = glm.radians(yaw)
        self.pitch = glm.radians(pitch)

        self.up = glm.vec3(0, 1, 0)
        self.right = glm.vec3(1, 0, 0)
        self.forward = glm.vec3(0, 0, -1)

        self.m_proj = glm.perspective(V_FOV, ASPECT_RATIO, NEAR, FAR)
        self.m_view = glm.mat4()

        self.frustum = Frustum(self)

    def update(self):
        """Actualiza los vectores direccionales y la matriz de vista."""
        self.update_vectors()
        self.update_view_matrix()

    def update_view_matrix(self):
        """Genera la matriz de vista usando la posición y dirección actuales."""
        self.m_view = glm.lookAt(self.position, self.position + self.forward, self.up)

    def update_vectors(self):
        """Recalcula los vectores forward, right y up según yaw y pitch."""
        self.forward.x = glm.cos(self.yaw) * glm.cos(self.pitch)
        self.forward.y = glm.sin(self.pitch)
        self.forward.z = glm.sin(self.yaw) * glm.cos(self.pitch)

        self.forward = glm.normalize(self.forward)
        self.right = glm.normalize(glm.cross(self.forward, glm.vec3(0, 1, 0)))
        self.up = glm.normalize(glm.cross(self.right, self.forward))

    def rotate_pitch(self, delta_y):
        """Ajusta el pitch limitándolo a un rango permitido."""
        self.pitch -= delta_y
        self.pitch = glm.clamp(self.pitch, -PITCH_MAX, PITCH_MAX)

    def rotate_yaw(self, delta_x):
        """Modifica el yaw de la cámara."""
        self.yaw += delta_x

    def move_left(self, velocity):
        """Mueve la cámara hacia la izquierda."""
        self.position -= self.right * velocity

    def move_right(self, velocity):
        """Mueve la cámara hacia la derecha."""
        self.position += self.right * velocity

    def move_up(self, velocity):
        """Mueve la cámara hacia arriba."""
        self.position += self.up * velocity

    def move_down(self, velocity):
        """Mueve la cámara hacia abajo."""
        self.position -= self.up * velocity

    def move_forward(self, velocity):
        """Desplaza la cámara hacia adelante."""
        self.position += self.forward * velocity

    def move_back(self, velocity):
        """Desplaza la cámara hacia atrás."""
        self.position -= self.forward * velocity
