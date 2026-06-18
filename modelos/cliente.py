class Cliente:
    def __init__(self, nombre, mesa):
        self.nombre = nombre
        self.mesa = mesa
        self.historial_pedidos = []

    def agregar_pedido(self, producto):
        self.historial_pedidos.append(producto)

    def __str__(self):
        return f"Cliente: {self.nombre} | Mesa: {self.mesa}"