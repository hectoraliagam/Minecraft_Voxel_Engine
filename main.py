# main.py

from app.settings import *
import moderngl as mgl
import pygame as pg
import sys
from app.shader_program import ShaderProgram
from app.scene import Scene
from app.player import Player
from app.textures import Textures


class VoxelEngine:
    """
    Motor principal del sistema voxel. Se encarga de inicializar OpenGL,
    configurar Pygame, gestionar el loop principal, actualizar la lógica
    del juego y renderizar la escena.
    """

    def __init__(self):
        """Inicializa el contexto gráfico, configuraciones de Pygame,
        OpenGL, reloj interno y estados iniciales del motor."""
        pg.init()
        pg.display.gl_set_attribute(pg.GL_CONTEXT_MAJOR_VERSION, MAJOR_VER)
        pg.display.gl_set_attribute(pg.GL_CONTEXT_MINOR_VERSION, MINOR_VER)
        pg.display.gl_set_attribute(pg.GL_CONTEXT_PROFILE_MASK, pg.GL_CONTEXT_PROFILE_CORE)
        pg.display.gl_set_attribute(pg.GL_DEPTH_SIZE, DEPTH_SIZE)
        pg.display.gl_set_attribute(pg.GL_MULTISAMPLESAMPLES, NUM_SAMPLES)

        pg.display.set_mode(WIN_RES, flags=pg.OPENGL | pg.DOUBLEBUF)
        self.ctx = mgl.create_context()

        self.ctx.enable(flags=mgl.DEPTH_TEST | mgl.CULL_FACE | mgl.BLEND)
        self.ctx.gc_mode = 'auto'

        self.clock = pg.time.Clock()
        self.delta_time = 0
        self.time = 0

        pg.event.set_grab(True)
        pg.mouse.set_visible(False)

        self.is_running = True
        self.on_init()

    def on_init(self):
        """Instancia y prepara los módulos principales:
        texturas, jugador, shaders y escena."""
        self.textures = Textures(self)
        self.player = Player(self)
        self.shader_program = ShaderProgram(self)
        self.scene = Scene(self)

    def update(self):
        """
        Actualiza el estado del jugador, shaders y escena.
        Controla el tiempo transcurrido y muestra el FPS en la ventana.
        """
        self.player.update()
        self.shader_program.update()
        self.scene.update()

        self.delta_time = self.clock.tick()
        self.time = pg.time.get_ticks() * 0.001
        pg.display.set_caption(f'{self.clock.get_fps() :.0f}')

    def render(self):
        """Limpia la pantalla, renderiza la escena y actualiza el buffer."""
        self.ctx.clear(color=BG_COLOR)
        self.scene.render()
        pg.display.flip()

    def handle_events(self):
        """Gestiona los eventos de Pygame como cerrar la ventana,
        presionar ESC y delega eventos al jugador."""
        for event in pg.event.get():
            if event.type == pg.QUIT or (event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE):
                self.is_running = False
            self.player.handle_event(event=event)

    def run(self):
        """
        Ejecuta el loop principal del motor: manejar eventos,
        actualizar la lógica y renderizar continuamente.
        """
        while self.is_running:
            self.handle_events()
            self.update()
            self.render()
        pg.quit()
        sys.exit()


if __name__ == '__main__':
    app = VoxelEngine()
    app.run()
