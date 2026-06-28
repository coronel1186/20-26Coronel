# Clase que representa un cliente del restaurante

class Cliente:
    def __init__(self, id_cliente: int, nombre: str, telefono: str):
        # Atributos del cliente
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.telefono = telefono

    # Método para mostrar la información como texto
    def __str__(self) -> str:
        return f"ID: {self.id_cliente} | Nombre: {self.nombre} | Teléfono: {self.telefono}"