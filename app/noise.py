# noise.py

from app.settings import SEED
from numba import njit
from opensimplex.internals import _noise2, _noise3, _init

# Inicialización de tablas de permutación para el ruido
perm, perm_grad_index3 = _init(seed=SEED)


@njit(cache=True)
def noise2(x, y):
    """
    Genera ruido OpenSimplex 2D utilizando las tablas de permutación
    inicializadas con la semilla global.
    """
    return _noise2(x, y, perm)


@njit(cache=True)
def noise3(x, y, z):
    """
    Genera ruido OpenSimplex 3D empleando las permutaciones y gradientes
    asociados a la semilla definida en la configuración.
    """
    return _noise3(x, y, z, perm, perm_grad_index3)
