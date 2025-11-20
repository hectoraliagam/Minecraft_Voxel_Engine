# shader_program.py

from app.settings import *


class ShaderProgram:
    """
    Administra todos los programas de shaders utilizados en la escena:
    chunks, marcador de voxel, agua y nubes. También configura uniformes
    iniciales y actualiza las matrices según la cámara del jugador.
    """

    def __init__(self, app):
        """Carga los shaders, almacena el contexto y establece los uniformes iniciales."""
        self.app = app
        self.ctx = app.ctx
        self.player = app.player
        # -------- shaders -------- #
        self.chunk = self.get_program(shader_name='chunk')
        self.voxel_marker = self.get_program(shader_name='voxel_marker')
        self.water = self.get_program('water')
        self.clouds = self.get_program('clouds')
        # ------------------------- #
        self.set_uniforms_on_init()

    def set_uniforms_on_init(self):
        """Configura uniformes iniciales para cada uno de los programas de shaders."""
        # chunk
        self.chunk['m_proj'].write(self.player.m_proj)
        self.chunk['m_model'].write(glm.mat4())
        self.chunk['u_texture_array_0'] = 1
        self.chunk['bg_color'].write(BG_COLOR)
        self.chunk['water_line'] = WATER_LINE

        # marker
        self.voxel_marker['m_proj'].write(self.player.m_proj)
        self.voxel_marker['m_model'].write(glm.mat4())
        self.voxel_marker['u_texture_0'] = 0

        # water
        self.water['m_proj'].write(self.player.m_proj)
        self.water['u_texture_0'] = 2
        self.water['water_area'] = WATER_AREA
        self.water['water_line'] = WATER_LINE

        # clouds
        self.clouds['m_proj'].write(self.player.m_proj)
        self.clouds['center'] = CENTER_XZ
        self.clouds['bg_color'].write(BG_COLOR)
        self.clouds['cloud_scale'] = CLOUD_SCALE

    def update(self):
        """Actualiza la matriz de vista en todos los shaders según la cámara del jugador."""
        self.chunk['m_view'].write(self.player.m_view)
        self.voxel_marker['m_view'].write(self.player.m_view)
        self.water['m_view'].write(self.player.m_view)
        self.clouds['m_view'].write(self.player.m_view)

    def get_program(self, shader_name):
        """
        Carga y compila un programa de shader basado en su nombre.
        Retorna un objeto program listo para usar.
        """
        with open(f'shaders/vertexes/{shader_name}.vert') as file:
            vertex_shader = file.read()

        with open(f'shaders/fragments/{shader_name}.frag') as file:
            fragment_shader = file.read()

        program = self.ctx.program(vertex_shader=vertex_shader, fragment_shader=fragment_shader)
        return program
