"""
main.py

Este archivo actúa como punto de entrada del programa. 
Aquí se realizan las siguientes operaciones:
- Se crea la tienda (TiendaService).
- Se registran 3 clientes y 1 administrador.
- Se añaden 5 productos de distintas categorías.
- Se listan los productos para mostrar el inventario inicial.
- Se realizan 3 pedidos por distintos clientes.
- Se muestran los pedidos realizados.
- Se consulta el histórico de pedidos de un cliente específico.
- Se muestra el inventario actualizado después de los pedidos.
"""

from models.producto import Producto, ProductoElectronico, ProductoRopa
from models.usuario import Cliente, Administrador
from models.pedido import Pedido
from services.tienda_service import TiendaService

# Creación de la tienda
tienda = TiendaService()

# ----- Registro de los usuarios -----
cliente1 = tienda.registrar_usuario(
    "cliente", nombre="Sofía", email="sofia@correo.com", direccion="Calle Olivo 101"
)
cliente2 = tienda.registrar_usuario(
    "cliente", nombre="Pablo", email="pablo@correo.com", direccion="Avenida Mar 202"
)
cliente3 = tienda.registrar_usuario(
    "cliente", nombre="Lucía", email="lucia@correo.com", direccion="Plaza Sol 303"
)
admin = tienda.registrar_usuario(
    "administrador", nombre="Raúl", email="raul@admin.com"
)

# ----- Añadimos los productos -----
p1 = ProductoElectronico("Tablet", 350, 8, 18)
p2 = ProductoRopa("Pantalón", 30, 40, "S", "Verde")
p3 = ProductoElectronico("Auriculares", 80, 20, 12)
p4 = ProductoRopa("Chaqueta", 60, 25, "XL", "Negra")
p5 = Producto("Agenda", 12, 60)

tienda.añadir_producto(p1)
tienda.añadir_producto(p2)
tienda.añadir_producto(p3)
tienda.añadir_producto(p4)
tienda.añadir_producto(p5)

# ----- Listamos los productos -----
print("\n==============================")
print("PRODUCTOS EN LA TIENDA")
print("==============================")
tienda.listar_productos()

print("\n==============================")
print("      INVENTARIO INICIAL")
print("==============================")
tienda.listar_productos()

# ----- Realizamos los pedidos -----
pedido1 = tienda.realizar_pedido(cliente1.id, [(p1, 1), (p2, 2)])
pedido2 = tienda.realizar_pedido(cliente2.id, [(p3, 1), (p5, 3)])
pedido3 = tienda.realizar_pedido(cliente3.id, [(p4, 2), (p2, 1), (p5, 1)])

print("\n==============================")
print("PEDIDOS REALIZADOS")
print("==============================")

print("\n------------------------------")
print("PEDIDO REALIZADO POR SOFÍA")
print("------------------------------")
print(pedido1)

print("\n------------------------------")
print("PEDIDO REALIZADO POR PABLO")
print("------------------------------")
print(pedido2)

print("\n------------------------------")
print("PEDIDO REALIZADO POR LUCÍA")
print("------------------------------")
print(pedido3)

# ----- Listamos los pedidos de la clienta Sofía -----
print("Histórico de pedidos de Sofía:")
pedidos_sofia = tienda.listar_pedidos_cliente(cliente1.id)
if pedidos_sofia:
    for pedido in pedidos_sofia:
        print(pedido)
else:
    print("No hay pedidos registrados para Sofía.")

print("\n==============================")
print("PEDIDOS QUE HA HECHO SOFÍA:")
print("==============================")
pedidos_sofia = tienda.listar_pedidos_cliente(cliente1.id)
if pedidos_sofia:
    for pedido in pedidos_sofia:
        print(pedido)
else:
    print("No hay pedidos registrados para Sofía.")

# ----- Mostramos el inventario actualizado -----
print("Inventario actualizado tras los pedidos:")
tienda.listar_productos()

print("\n==============================")
print("INVENTARIO DESPUÉS DE LOS PEDIDOS")
print("==============================")
tienda.listar_productos()
