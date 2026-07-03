# Clase hija Bebida - Hereda de Producto
from modelos.producto import Producto

class Bebida(Producto):
    def __init__(self, nombre: str, precio: float, disponible: bool, volumen_ml: int):
        super().__init__(nombre, precio, disponible)
        self.volumen_ml = volumen_ml

    def mostrar_informacion(self) -> None:
        estado = "Disponible" if self.disponible else "No disponible"
        print(f"Bebida: {self.nombre}")
        print(f"Precio: ${self.obtener_precio():.2f}")
        print(f"Estado: {estado}")
        print(f"Volumen: {self.volumen_ml} ml")