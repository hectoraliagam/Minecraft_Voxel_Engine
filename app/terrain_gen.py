# terrain_gen.py

from app.noise import noise2, noise3
from random import random
from app.settings import *


@njit
def get_height(x, z):
    """
    Calcula la altura del terreno en las coordenadas (x, z) usando ruido fractal
    y una máscara de isla para limitar el terreno a una zona circular.

    Parámetros:
        x (int | float): Coordenada X del punto.
        z (int | float): Coordenada Z del punto.

    Retorna:
        int: Altura del terreno en la posición dada.
    """
    # island mask
    island = 1 / (pow(0.0025 * math.hypot(x - CENTER_XZ, z - CENTER_XZ), 20) + 0.0001)
    island = min(island, 1)

    # amplitude
    a1 = CENTER_Y
    a2, a4, a8 = a1 * 0.5, a1 * 0.25, a1 * 0.125

    # frequency
    f1 = 0.005
    f2, f4, f8 = f1 * 2, f1 * 4, f1 * 8

    if noise2(0.1 * x, 0.1 * z) < 0:
        a1 /= 1.07

    height = 0
    height += noise2(x * f1, z * f1) * a1 + a1
    height += noise2(x * f2, z * f2) * a2 - a2
    height += noise2(x * f4, z * f4) * a4 + a4
    height += noise2(x * f8, z * f8) * a8 - a8

    height = max(height, noise2(x * f8, z * f8) + 2)
    height *= island

    return int(height)


@njit
def get_index(x, y, z):
    """
    Convierte coordenadas locales (x, y, z) de un chunk en un índice lineal
    dentro del arreglo de voxels.

    Parámetros:
        x, y, z (int): Coordenadas del voxel en el chunk.

    Retorna:
        int: Índice lineal correspondiente.
    """
    return x + CHUNK_SIZE * z + CHUNK_AREA * y


@njit
def set_voxel_id(voxels, x, y, z, wx, wy, wz, world_height):
    """
    Determina y asigna el ID del voxel según su altura, tipo de terreno y reglas
    de generación (caves, nieve, piedra, arena, etc.). También puede colocar árboles.

    Parámetros:
        voxels (array): Arreglo lineal de IDs de voxels.
        x, y, z (int): Coordenadas dentro del chunk.
        wx, wy, wz (int): Coordenadas globales en el mundo.
        world_height (int): Altura del terreno en esa posición.
    """
    voxel_id = 0

    if wy < world_height - 1:
        # create caves
        if (noise3(wx * 0.09, wy * 0.09, wz * 0.09) > 0 and
                noise2(wx * 0.1, wz * 0.1) * 3 + 3 < wy < world_height - 10):
            voxel_id = 0

        else:
            voxel_id = STONE
    else:
        rng = int(7 * random())
        ry = wy - rng
        if SNOW_LVL <= ry < world_height:
            voxel_id = SNOW

        elif STONE_LVL <= ry < SNOW_LVL:
            voxel_id = STONE

        elif DIRT_LVL <= ry < STONE_LVL:
            voxel_id = DIRT

        elif GRASS_LVL <= ry < DIRT_LVL:
            voxel_id = GRASS

        else:
            voxel_id = SAND

    # setting ID
    voxels[get_index(x, y, z)] = voxel_id

    # place tree
    if wy < DIRT_LVL:
        place_tree(voxels, x, y, z, voxel_id)


@njit
def place_tree(voxels, x, y, z, voxel_id):
    """
    Intenta colocar un árbol en la posición dada si se cumplen las condiciones:
    terreno de tipo césped, probabilidad aleatoria, espacio suficiente y límites
    del chunk. Coloca tronco, hojas y estructura superior.

    Parámetros:
        voxels (array): Arreglo lineal de voxels.
        x, y, z (int): Coordenadas del posible árbol.
        voxel_id (int): ID actual del voxel (debe ser GRASS).
    """
    rnd = random()
    if voxel_id != GRASS or rnd > TREE_PROBABILITY:
        return None
    if y + TREE_HEIGHT >= CHUNK_SIZE:
        return None
    if x - TREE_H_WIDTH < 0 or x + TREE_H_WIDTH >= CHUNK_SIZE:
        return None
    if z - TREE_H_WIDTH < 0 or z + TREE_H_WIDTH >= CHUNK_SIZE:
        return None

    # dirt under the tree
    voxels[get_index(x, y, z)] = DIRT

    # leaves
    m = 0
    for n, iy in enumerate(range(TREE_H_HEIGHT, TREE_HEIGHT - 1)):
        k = iy % 2
        rng = int(random() * 2)
        for ix in range(-TREE_H_WIDTH + m, TREE_H_WIDTH - m * rng):
            for iz in range(-TREE_H_WIDTH + m * rng, TREE_H_WIDTH - m):
                if (ix + iz) % 4:
                    voxels[get_index(x + ix + k, y + iy, z + iz + k)] = LEAVES
        m += 1 if n > 0 else 3 if n > 1 else 0

    # tree trunk
    for iy in range(1, TREE_HEIGHT - 2):
        voxels[get_index(x, y + iy, z)] = WOOD

    # top
    voxels[get_index(x, y + TREE_HEIGHT - 2, z)] = LEAVES
