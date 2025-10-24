"""
tienda_online/models/usuario.py

Este módulo define la jerarquía de usuarios de la tienda online:
- Usuario: clase base común para todos los usuarios.
- Cliente: hereda de Usuario y añade dirección postal.
- Administrador: hereda de Usuario y sobrescribe comportamiento de administrador.
"""

import uuid
from typing import List


class Usuario:
    """
    Clase base que representa a cualquier usuario del sistema.

    Atributos:
        id (str): Identificador único generado automáticamente.
        nombre (str): Nombre del usuario.
        email (str): Correo electrónico del usuario.
    """

    def __init__(self, nombre: str, email: str) -> None:
        """
        Inicializa un nuevo usuario.

        Args:
            nombre (str): Nombre del usuario.
            email (str): Correo electrónico del usuario.
        """
        self.id: str = str(uuid.uuid4())
        self.nombre: str = nombre
        self.email: str = email

    def is_admin(self) -> bool:
        """
        Indica si el usuario es administrador.

        Returns:
            bool: False por defecto. Se sobrescribe en Administrador.
        """
        return False

    def __str__(self) -> str:
        """
        Devuelve una representación legible del usuario.

        Returns:
            str: Identificador, nombre y correo electrónico.
        """
        return f"[Usuario {self.id}] {self.nombre} - {self.email}"


class Cliente(Usuario):
    """
    Clase que representa a un cliente de la tienda.

    Atributos adicionales:
        direccion (str): Dirección postal del cliente.
    """

    def __init__(self, nombre: str, email: str, direccion: str) -> None:
        """
        Inicializa un cliente.

        Args:
            nombre (str): Nombre del cliente.
            email (str): Correo electrónico del cliente.
            direccion (str): Dirección postal.
        """
        super().__init__(nombre, email)
        self.direccion: str = direccion

    def __str__(self) -> str:
        """
        Devuelve una representación legible del cliente.

        Returns:
            str: Identificador, nombre, correo y dirección.
        """
        return f"[Cliente {self.id}] {self.nombre} - {self.email} - Dirección: {self.direccion}"


class Administrador(Usuario):
    """
    Clase que representa a un administrador de la tienda.
    """

    def is_admin(self) -> bool:
        """
        Indica si el usuario es administrador.

        Returns:
            bool: True siempre para administradores.
        """
        return True

    def __str__(self) -> str:
        """
        Devuelve una representación legible del administrador.

        Returns:
            str: Identificador, nombre y correo.
        """
        return f"[Admin {self.id}] {self.nombre} - {self.email}"
