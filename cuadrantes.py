import mss
import numpy as np

# Configuración de cuadrantes
FILAS = 12
COLUMNAS = 20

with mss.mss() as sct:
    monitor = sct.monitors[1]  # Pantalla principal
    screen_width = monitor["width"]
    screen_height = monitor["height"]

print("Resolución:", screen_width, "x", screen_height)

# Tamaño de cada cuadrante
cell_width = screen_width // COLUMNAS
cell_height = screen_height // FILAS

print("Cada celda mide:", cell_width, "x", cell_height)