from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear restaurante
restaurante = Restaurante("Restaurante La Amazónica")

# Crear productos
producto1 = Producto("Arroz con carne", 6.25)
producto2 = Producto("Jugo de limón", 1.50)

# Crear clientes
cliente1 = Cliente("Nayeli Sánchez", "1234567890")
cliente2 = Cliente("José Méndez", "0967120957")

# Agregar productos
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

# Agregar clientes
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar información
print("=== SISTEMA DEL RESTAURANTE ===")
print(f"Nombre: {restaurante.nombre}")

restaurante.mostrar_productos()
restaurante.mostrar_clientes()