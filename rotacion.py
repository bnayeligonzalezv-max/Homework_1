# Ejemplo: python3 rotacion.py 1 0 0 180 y

import numpy as np
import sys

def rot_x(x: float, y: float, z: float, ang: float) -> np.ndarray:
    """Rotación sobre el eje X."""
    return np.array([
        x,
        y*np.cos(ang) - z*np.sin(ang),
        y*np.sin(ang) + z*np.cos(ang)
    ])

def rot_y(x: float, y: float, z: float, ang: float) -> np.ndarray:
    """Rotación sobre el eje Y."""
    return np.array([
        x*np.cos(ang) + z*np.sin(ang),
        y,
        -x*np.sin(ang) + z*np.cos(ang)
    ])

def rot_z(x: float, y: float, z: float, ang: float) -> np.ndarray:
    """Rotación sobre el eje Z."""
    return np.array([
        x*np.cos(ang) - y*np.sin(ang),
        x*np.sin(ang) + y*np.cos(ang),
        z
    ])

def rotar(x: float, y: float, z: float, ang: float, eje: str) -> np.ndarray:
    """Aplica la rotación al vector según el eje especificado."""
    if eje == 'x':
        return rot_x(x, y, z, ang)
    if eje == 'y':
        return rot_y(x, y, z, ang)
    if eje == 'z':
        return rot_z(x, y, z, ang)
    raise ValueError("Eje inválido: use 'x', 'y' o 'z'.")

# --- Bloque principal ---
if len(sys.argv) != 6:
	print("Formato: python3 rotacion.py x y z angulo eje")
	exit(0)

x, y, z = map(float, sys.argv[1:4])
angulo = np.radians(float(sys.argv[4]))
eje = sys.argv[5].lower()
resultado = rotar(x, y, z, angulo, eje)
print("Resultado:", np.round(resultado, 6))
