"""
tienda_online/models/producto.py

Este módulo define la clase base Producto y dos subclases especializadas:
- ProductoElectronico: añade la información de garantía.
- ProductoRopa: añade la información de talla y color.

Cada producto tiene un identificador único, un nombre, un precio y un stock.
"""

import uuid


class Producto:
    """
    Clase base para todos los productos de la tienda.

    Atributos:
        id (str): Identificador único generado automáticamente.
        nombre (str): Nombre del producto.
        precio (float): Precio unitario del producto.
        stock (int): Cantidad disponible en inventario.
    """

    def __init__(self, nombre: str, precio: float, stock: int) -> None:
        """
        Inicializa un producto con nombre, precio y stock.

        Args:
            nombre (str): Nombre del producto.
            precio (float): Precio unitario.
            stock (int): Cantidad disponible.
        """
        self.id: str = str(uuid.uuid4())  # identificador único
        self.nombre: str = nombre
        self.precio: float = precio
        self.stock: int = stock

    def tiene_stock(self, cantidad: int) -> bool:
        """
        Comprueba si hay stock suficiente para una cantidad solicitada.

        Args:
            cantidad (int): Cantidad que se desea consultar.

        Returns:
            bool: True si hay stock suficiente, False en caso contrario.
        """
        return self.stock >= cantidad

    def actualizar_stock(self, cantidad: int) -> None:
        """
        Actualiza el stock sumando la cantidad indicada.

        Args:
            cantidad (int): Número de unidades a añadir o restar.
                           Puede ser positivo (reposición) o negativo (venta).
        """
        self.stock += cantidad

    def __str__(self) -> str:
        """
        Devuelve una representación legible del producto.

        Returns:
            str: Nombre, precio y stock del producto.
        """
        return f"{self.nombre} - {self.precio:.2f}€ (Stock: {self.stock})"


class ProductoElectronico(Producto):
    """
    Subclase para productos electrónicos.

    Atributos adicionales:
        garantia_meses (int): Meses de garantía del producto.
    """

    def __init__(self, nombre: str, precio: float, stock: int, garantia_meses: int) -> None:
        """
        Inicializa un producto electrónico.

        Args:
            nombre (str): Nombre del producto.
            precio (float): Precio unitario.
            stock (int): Cantidad disponible.
            garantia_meses (int): Meses de garantía del producto.
        """
        super().__init__(nombre, precio, stock)
        self.garantia_meses: int = garantia_meses

    def __str__(self) -> str:
        """
        Devuelve una representación legible del producto electrónico.

        Returns:
            str: Nombre, precio, stock y garantía.
        """
        return (
            f"{self.nombre} - {self.precio:.2f}€ "
            f"(Stock: {self.stock}, Garantía: {self.garantia_meses} meses)"
        )


class ProductoRopa(Producto):
    """
    Subclase para productos de ropa.

    Atributos adicionales:
        talla (str): Talla de la prenda.
        color (str): Color de la prenda.
    """

    def __init__(self, nombre: str, precio: float, stock: int, talla: str, color: str) -> None:
        """
        Inicializa un producto de ropa.

        Args:
            nombre (str): Nombre del producto.
            precio (float): Precio unitario.
            stock (int): Cantidad disponible.
            talla (str): Talla de la prenda.
            color (str): Color de la prenda.
        """
        super().__init__(nombre, precio, stock)
        self.talla: str = talla
        self.color: str = color

    def __str__(self) -> str:
        """
        Devuelve una representación legible del producto de ropa.

        Returns:
            str: Nombre, precio, stock, talla y color.
        """
        return (
            f"{self.nombre} - {self.precio:.2f}€ "
            f"(Stock: {self.stock}, Talla: {self.talla}, Color: {self.color})"
        )
