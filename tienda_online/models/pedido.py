"""
tienda_online/models/pedido.py

Este módulo define la clase Pedido, que representa un pedido realizado
por un cliente dentro de la tienda online. Cada pedido incluye un identificador
único, el id del usuario que lo realiza, una lista de productos con sus cantidades,
la fecha de creación y la capacidad de calcular el importe total.
"""

import uuid
from datetime import datetime
from typing import Dict
from models.producto import Producto


class Pedido:
    """
    Clase que representa un pedido de un cliente.

    Atributos:
        id (str): Identificador único generado automáticamente.
        usuario_id (str): Id del cliente que realiza el pedido.
        productos (list): Lista de tuplas (Producto, cantidad).
        fecha (datetime): Fecha y hora en la que se creó el pedido.
    """

    def __init__(self, usuario_id: str, productos: list) -> None:
        """
        Inicializa un nuevo pedido.

        Args:
            usuario_id (str): Id del cliente que realiza el pedido.
            productos (list): Lista de tuplas (Producto, cantidad).
        """
        self.id: str = str(uuid.uuid4())
        self.usuario_id: str = usuario_id
        self.productos: list = productos
        self.fecha: datetime = datetime.now()

    def calcular_total(self) -> float:
        """
        Calcula el importe total del pedido.

        Returns:
            float: Suma de precio * cantidad de todos los productos.
        """
        return sum(prod.precio * cant for prod, cant in self.productos)

    def __str__(self) -> str:
        """
        Devuelve una representación en texto legible del pedido.

        Returns:
            str: Resumen del pedido con id, usuario, fecha, productos y total.
        """
        productos_str = ", ".join(
            f"{prod.nombre} x{cant}" for prod, cant in self.productos
        )
        return (
            f"Pedido {self.id} | Cliente: {self.usuario_id} | "
            f"Fecha: {self.fecha.strftime('%Y-%m-%d %H:%M')} | "
            f"Productos: {productos_str} | Total: {self.calcular_total():.2f}€"
        )
