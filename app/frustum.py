# frustum.py

from app.settings import *


class Frustum:
    """
    Calcula y gestiona el frustum de la cámara para determinar si un objeto
    (en este caso un chunk) está dentro del área visible.
    """

    def __init__(self, camera):
        """Inicializa los parámetros del frustum basados en el FOV y la cámara."""
        self.cam: Camera = camera

        self.factor_y = 1.0 / math.cos(half_y := V_FOV * 0.5)
        self.tan_y = math.tan(half_y)

        self.factor_x = 1.0 / math.cos(half_x := H_FOV * 0.5)
        self.tan_x = math.tan(half_x)

    def is_on_frustum(self, chunk):
        """
        Determina si el chunk está dentro del frustum de la cámara
        utilizando intersección con un volumen esférico que envuelve al chunk.
        """

        # vector hacia el centro de la esfera que representa al chunk
        sphere_vec = chunk.center - self.cam.position

        # verificar si está fuera de los planos NEAR y FAR
        sz = glm.dot(sphere_vec, self.cam.forward)
        if not (NEAR - CHUNK_SPHERE_RADIUS <= sz <= FAR + CHUNK_SPHERE_RADIUS):
            return False

        # verificar planos TOP y BOTTOM
        sy = glm.dot(sphere_vec, self.cam.up)
        dist = self.factor_y * CHUNK_SPHERE_RADIUS + sz * self.tan_y
        if not (-dist <= sy <= dist):
            return False

        # verificar planos LEFT y RIGHT
        sx = glm.dot(sphere_vec, self.cam.right)
        dist = self.factor_x * CHUNK_SPHERE_RADIUS + sz * self.tan_x
        if not (-dist <= sx <= dist):
            return False

        return True
