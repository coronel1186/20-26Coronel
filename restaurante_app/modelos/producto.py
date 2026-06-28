# Clase que representa un producto del restaurante

class Producto:
    def __init__(self, codigo: str, nombre: str, precio: float, disponible: bool):
        # Atributos con tipos de datos claros
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.disponible = disponible

    # Método para mostrar la información como texto
    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "No disponible"
        return f"{self.codigo} | {self.nombre} | Precio: ${self.precio:.2f} | {estado}"