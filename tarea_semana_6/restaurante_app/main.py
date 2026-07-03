# Archivo principal - Punto de arranque del programa
from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

def main() -> None:
    print("="*50)
    print("SISTEMA DE GESTION DE RESTAURANTE")
    print("="*50)

    mi_restaurante = Restaurante("Sabores del Mundo")
    print(f"\nRestaurante creado: {mi_restaurante.nombre}")

    print("\nCreando platillos...")
    platillo1 = Platillo("Lasaña", 12.50, True, 450)
    platillo2 = Platillo("Ensalada Cesar", 8.00, True, 320)

    print("\nCreando bebidas...")
    bebida1 = Bebida("Jugo Natural", 3.50, True, 500)
    bebida2 = Bebida("Limonada", 2.50, False, 400)

    print("\nAgregando productos al restaurante...")
    mi_restaurante.agregar_producto(platillo1)
    mi_restaurante.agregar_producto(platillo2)
    mi_restaurante.agregar_producto(bebida1)
    mi_restaurante.agregar_producto(bebida2)

    mi_restaurante.mostrar_productos()

    print("\n" + "="*50)
    print("PROGRAMA EJECUTADO CORRECTAMENTE")
    print("="*50)

if __name__ == "__main__":
    main()