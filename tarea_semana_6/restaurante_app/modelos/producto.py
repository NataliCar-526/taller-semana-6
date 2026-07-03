# Clase padre Producto - Representa un producto general del restaurante
class Producto:
    def __init__(self, nombre: str, precio: float, disponible: bool):
        self.nombre = nombre
        self.__precio = precio
        self.disponible = disponible

    def mostrar_informacion(self) -> None:
        estado = "Disponible" if self.disponible else "No disponible"
        print(f"Producto: {self.nombre}")
        print(f"Precio: ${self.__precio:.2f}")
        print(f"Estado: {estado}")

    def obtener_precio(self) -> float:
        return self.__precio

    def cambiar_precio(self, nuevo_precio: float) -> None:
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("Error: El precio debe ser mayor a cero.")