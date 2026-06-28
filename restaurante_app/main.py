# Archivo principal: aquí se ejecuta todo el programa

from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente

def ejecutar_sistema():
    # Crear el restaurante
    mi_restaurante = Restaurante(nombre="El Buen Sabor")

    # --------------------------
    # Crear solo 2 productos
    # --------------------------
    producto1 = Producto("P01", "Encebollado", 5.00, True)
    producto2 = Producto("P02", "Jugo de Maracuyá", 1.50, True)

    # Agregar productos al restaurante
    mi_restaurante.agregar_producto(producto1)
    mi_restaurante.agregar_producto(producto2)

    # --------------------------
    # Crear 2 clientes
    # --------------------------
    cliente1 = Cliente(1, "Ana Torres", "0981234567")
    cliente2 = Cliente(2, "Luis Méndez", "0997654321")

    # Agregar clientes al restaurante
    mi_restaurante.agregar_cliente(cliente1)
    mi_restaurante.agregar_cliente(cliente2)

    # --------------------------
    # Mostrar toda la información
    # --------------------------
    print(f"===== SISTEMA DE GESTIÓN: {mi_restaurante.nombre} =====")
    mi_restaurante.mostrar_productos()
    mi_restaurante.mostrar_clientes()

# Ejecutar el programa solo si abrimos este archivo
if __name__ == "__main__":
    ejecutar_sistema()