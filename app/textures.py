# textures.py

import pygame as pg
import moderngl as mgl


class Textures:
    """
    Gestiona y carga las texturas utilizadas por la aplicación.  
    Inicializa las texturas principales, incluyendo texturas simples y
    texturas en arreglo (texture arrays), y las asigna a unidades de textura
    específicas para ser usadas por los shaders.
    """
    def __init__(self, app):
        """
        Inicializa el sistema de texturas y carga:
        - texture_0: textura base (frame)
        - texture_1: textura del agua
        - texture_array_0: arreglo de texturas para bloques/voxels

        Parámetros:
            app: Instancia principal de la aplicación que contiene el contexto OpenGL.
        """
        self.app = app
        self.ctx = app.ctx

        # load textures
        self.texture_0 = self.load('frame.png')
        self.texture_1 = self.load('water.png')
        self.texture_array_0 = self.load('tex_array_0.png', is_tex_array=True)

        # assign texture unit
        self.texture_0.use(location=0)
        self.texture_array_0.use(location=1)
        self.texture_1.use(location=2)

    def load(self, file_name, is_tex_array=False):
        """
        Carga una imagen desde 'assets/' como textura.  
        Si is_tex_array=True, divide la imagen en capas para crear un
        texture array adecuado para múltiples materiales o voxels.

        Parámetros:
            file_name (str): Nombre del archivo dentro de la carpeta assets/.
            is_tex_array (bool): Indica si la textura debe ser tratada como un arreglo.

        Retorna:
            moderngl.Texture | moderngl.TextureArray: La textura creada lista para usar.
        """
        texture = pg.image.load(f'assets/{file_name}')
        texture = pg.transform.flip(texture, flip_x=True, flip_y=False)

        if is_tex_array:
            num_layers = 3 * texture.get_height() // texture.get_width()  # 3 textures per layer
            texture = self.app.ctx.texture_array(
                size=(texture.get_width(), texture.get_height() // num_layers, num_layers),
                components=4,
                data=pg.image.tostring(texture, 'RGBA')
            )
        else:
            texture = self.ctx.texture(
                size=texture.get_size(),
                components=4,
                data=pg.image.tostring(texture, 'RGBA', False)
            )
        texture.anisotropy = 32.0
        texture.build_mipmaps()
        texture.filter = (mgl.NEAREST, mgl.NEAREST)
        return texture
