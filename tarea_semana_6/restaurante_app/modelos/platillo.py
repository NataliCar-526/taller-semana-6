# Clase hija Platillo - Hereda de Producto
from modelos.producto import Producto

class Platillo(Producto):
    def __init__(self, nombre: str, precio: float, disponible: bool, calorias: int):
        super().__init__(nombre, precio, disponible)
        self.calorias = calorias

    def mostrar_informacion(self) -> None:
        estado = "Disponible" if self.disponible else "No disponible"
        print(f"Platillo: {self.nombre}")
        print(f"Precio: ${self.obtener_precio():.2f}")
        print(f"Estado: {estado}")
        print(f"Calorias: {self.calorias} kcal")