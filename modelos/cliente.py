class Cliente:
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula

    def mostrar(self):
        print(f"Cliente: {self.nombre}")
        print(f"Cédula: {self.cedula}")