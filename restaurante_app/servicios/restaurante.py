# Clase que gestiona los productos y clientes

from typing import List
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.lista_productos: List[Producto] = []  # Lista para guardar productos
        self.lista_clientes: List[Cliente] = []    # Lista para guardar clientes

    # Método para agregar un producto
    def agregar_producto(self, producto: Producto) -> None:
        self.lista_productos.append(producto)

    # Método para agregar un cliente
    def agregar_cliente(self, cliente: Cliente) -> None:
        self.lista_clientes.append(cliente)

    # Método para mostrar todos los productos
    def mostrar_productos(self) -> None:
        print("\n--- Lista de Productos ---")
        for item in self.lista_productos:
            print(item)

    # Método para mostrar todos los clientes
    def mostrar_clientes(self) -> None:
        print("\n--- Lista de Clientes ---")
        for item in self.lista_clientes:
            print(item)