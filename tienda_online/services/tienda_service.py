"""
tienda_online/services/tienda_service.py

Clase de servicios de la tienda online. Gestiona de forma centralizada
los usuarios (clientes y administradores), los productos y los pedidos.
Permite registrar usuarios, añadir/eliminar/listar productos, realizar
pedidos verificando stock y consultar los pedidos de un cliente.
"""

from models.usuario import Cliente, Administrador
from models.producto import Producto
from models.pedido import Pedido


class TiendaService:
    """
    Clase que gestiona usuarios, productos y pedidos.

    Atributos:
        usuarios (list): Lista de clientes y administradores registrados.
        productos (list): Lista de productos en el inventario.
        pedidos (list): Lista de pedidos realizados en la tienda.
    """

    def __init__(self):
        """
        Inicializa la tienda con listas vacías de usuarios, productos y pedidos.
        """
        self.usuarios = []   # lista de clientes y administradores
        self.productos = []  # lista de productos en inventario
        self.pedidos = []    # lista de pedidos realizados

    # ----- Usuarios -----
    def registrar_usuario(self, tipo: str, **atributos):
        """
        Registra un nuevo usuario en la tienda según su tipo.

        Args:
            tipo (str): "cliente" o "administrador".
            **atributos: Atributos necesarios para crear el usuario.

        Returns:
            Usuario: Objeto Cliente o Administrador creado.
        """
        if tipo.lower() == "cliente":
            usuario = Cliente(**atributos)
        elif tipo.lower() == "administrador":
            usuario = Administrador(**atributos)
        else:
            raise ValueError("Tipo de usuario no válido")

        self.usuarios.append(usuario)
        return usuario

    def listar_usuarios(self):
        """
        Imprime todos los usuarios registrados en la tienda.
        """
        for u in self.usuarios:
            print(u)

    # ----- Productos -----
    def añadir_producto(self, producto: Producto):
        """
        Añade un producto al inventario.

        Args:
            producto (Producto): Producto que se va a añadir.
        """
        self.productos.append(producto)

    def eliminar_producto(self, producto: str):
        """
        Elimina un producto del inventario.

        Args:
            producto (str): Identificador o referencia del producto a eliminar.
        """
        self.productos = [p for p in self.productos if p != producto]

    def listar_productos(self):
        """
        Imprime todos los productos disponibles en el inventario.
        """
        for p in self.productos:
            print(p)

    # ----- Pedidos -----
    def realizar_pedido(self, cliente_id: str, lista_productos: list):
        """
        Realiza un pedido verificando stock y actualizando inventario.

        Args:
            cliente_id (str): Id del cliente que realiza el pedido.
            lista_productos (list): Lista de tuplas (Producto, cantidad).

        Returns:
            Pedido: Objeto Pedido generado.
        """
        # Buscar cliente válido
        cliente = next((u for u in self.usuarios if u.id == cliente_id and isinstance(u, Cliente)), None)
        if not cliente:
            raise ValueError("Cliente no encontrado")

        # Verificar stock
        for prod, cant in lista_productos:
            if not prod.tiene_stock(cant):
                raise ValueError(f"No hay suficiente stock de {prod.nombre}")

        # Actualizar stock
        for prod, cant in lista_productos:
            prod.actualizar_stock(cant)

        # Crear pedido
        pedido = Pedido(cliente, lista_productos)
        self.pedidos.append(pedido)
        return pedido

    def listar_pedidos_cliente(self, cliente_id: str):
        """
        Devuelve todos los pedidos de un cliente por su id.

        Args:
            cliente_id (str): Identificador del cliente.

        Returns:
            list: Lista de pedidos realizados por el cliente.
        """
        pedidos_cliente = [p for p in self.pedidos if p.usuario_id == cliente_id]
        return pedidos_cliente
