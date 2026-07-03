# Tarea Semana 6 - Sistema de Gestión de Restaurante

**Estudiante:** Natalia Belén Carvajal Díaz

---

## Descripción del sistema

Este proyecto implementa una versión mejorada del sistema de gestión de restaurante utilizando Programación Orientada a Objetos (POO) en Python. El sistema aplica los principios de herencia, encapsulación y polimorfismo a través de una jerarquía de clases para productos del restaurante.

---

### Atributos de la clase padre Producto
- nombre: str
- __precio: float (encapsulado)
- disponible: bool

### Atributos de las clases hijas
- Platillo: calorias (int)
- Bebida: volumen_ml (int)

---

## Encapsulación aplicada

El atributo `__precio` ha sido encapsulado en la clase `Producto`. Para acceder y modificar este atributo se implementaron dos métodos:

- `obtener_precio()`: permite consultar el valor del precio (getter).
- `cambiar_precio(nuevo_precio)`: permite modificar el precio, validando que el nuevo valor sea mayor a cero (setter).

Esto asegura que el precio no pueda ser modificado directamente desde fuera de la clase, protegiendo la integridad de los datos.

---

## Polimorfismo demostrado

El polimorfismo se evidencia en el método `mostrar_informacion()`, el cual es sobrescrito en las clases hijas `Platillo` y `Bebida`. Al recorrer la lista de productos en la clase `Restaurante`, cada objeto ejecuta su propia versión del método:

- `Platillo.mostrar_informacion()` muestra además las calorías.
- `Bebida.mostrar_informacion()` muestra además el volumen en ml.

Esto permite que el mismo método se comporte de manera diferente según el tipo de objeto, demostrando el principio de polimorfismo.

---

## Reflexión personal

Aplicar herencia, encapsulación y polimorfismo en proyectos Python modulares es fundamental para escribir código más organizado, reutilizable y seguro.

### Herencia
Permite reutilizar código y establecer relaciones lógicas entre clases. En este proyecto, `Platillo` y `Bebida` comparten atributos y métodos de `Producto` sin necesidad de duplicar código.

### Encapsulación
Protege los datos sensibles y controla como se accede a ellos. El atributo `__precio` no puede ser modificado directamente, lo que evita que se establezcan valores inválidos.

### Polimorfismo
Permite que un mismo método se comporte de manera diferente según el tipo de objeto. Esto facilita extender el sistema en el futuro, agregando nuevas clases hijas sin modificar el código existente.

En conjunto, estos principios hacen que el código sea más fácil de mantener, entender y escalar, lo cual es esencial en proyectos de software de cualquier tamaño.
