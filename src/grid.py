import numpy as np
class Grid2D:  
    """_Representación de una malla 2D para la simulación de problemas de transferencia de calor."""
    def __init__(self, Lx, Ly, Nx, Ny, T0):
        # Geometría del dominio
        self.Lx = float(Lx)
        self.Ly = float(Ly)
        # Número de nodos en cada dirección (discretización espacial)
        self.Nx = int(Nx)
        self.Ny = int(Ny)
        # Inicialización de la malla y las variables. Validación geométrica
        if self.Lx <= 0 or self.Ly <= 0:
            raise ValueError("Las dimensiones Lx y Ly deben ser positivas.")
        if self.Nx < 2 or self.Ny < 2:
            raise ValueError("Se requieren al menos dos nodos por dirección.")
        # Cálculo de los pasos espaciales entre nodos
        self.dx = self.Lx / (self.Nx - 1)
        self.dy = self.Ly / (self.Ny - 1)
        # Creación de la malla 2D y asignación de valores iniciales
        x = np.linspace(0, self.Lx, self.Nx)
        y = np.linspace(0, self.Ly, self.Ny)
        self.X, self.Y = np.meshgrid(x, y)
        # Inicialización de la temperatura y velocidades
        self.T = np.full((self.Ny, self.Nx), T0, dtype=float)
        self.ux = np.zeros((self.Ny, self.Nx), dtype=float)
        self.uy = np.zeros((self.Ny, self.Nx), dtype=float)