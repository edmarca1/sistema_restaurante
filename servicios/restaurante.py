class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def registrar_producto(self, producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_estado(self):
        print(f"=== {self.nombre.upper()} ===")
        print("\nMenú Disponible:")
        for prod in self.productos:
            print(f"  - {prod}")
        
        print("\nClientes Activos y Consumo:")
        for cli in self.clientes:
            print(f"\n* {cli}")
            if cli.historial_pedidos:
                for prod in cli.historial_pedidos:
                    print(f"    -> {prod.nombre}: ${prod.precio:.2f}")
            else:
                print("    -> Sin pedidos registrados.")