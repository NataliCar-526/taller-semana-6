# Clase Restaurante - Administra una lista de productos
from modelos.producto import Producto

class Restaurante:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos: list[Producto] = []

    def agregar_producto(self, producto: Producto) -> None:
        self.productos.append(producto)
        print(f"Producto agregado: {producto.nombre}")

    def mostrar_productos(self) -> None:
        if not self.productos:
            print("No hay productos registrados.")
            return
        print("\nPRODUCTOS DEL RESTAURANTE:")
        print("-" * 50)
        for producto in self.productos:
            producto.mostrar_informacion()
            print("-" * 30)
        print("-" * 50)

    def mostrar_info(self) -> None:
        print("\n" + "="*50)
        print(f"RESTAURANTE: {self.nombre}")
        print("="*50)
        self.mostrar_productos()