from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def iniciar_programa():
    # Inicializar el restaurante
    mi_restaurante = Restaurante("Restaurante Gourmet")

    # Crear los productos del menú
    plato1 = Producto("Asado de Tira", 15.50, "Comida")
    plato2 = Producto("Arroz con Pollo", 8.00, "Comida")
    bebida1 = Producto("Limonada Natural", 2.50, "Bebida")

    # Registrar productos en el sistema del restaurante
    mi_restaurante.registrar_producto(plato1)
    mi_restaurante.registrar_producto(plato2)
    mi_restaurante.registrar_producto(bebida1)

    # Crear los clientes
    cliente1 = Cliente("Carlos Mendoza", 4)
    cliente2 = Cliente("Ana Robles", 2)

    # Asignar consumos a los clientes
    cliente1.agregar_pedido(plato1)
    cliente1.agregar_pedido(bebida1)
    cliente2.agregar_pedido(plato2)

    # Registrar clientes en el restaurante
    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    # Mostrar el reporte final en consola
    mi_restaurante.mostrar_estado()

if __name__ == "__main__":
    iniciar_programa()