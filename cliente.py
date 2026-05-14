from excepciones import ClienteError


class Cliente:

    def __init__(self, nombre, correo, telefono):

        if nombre.strip() == "":
            raise ClienteError("El nombre no puede estar vacío")

        if "@" not in correo:
            raise ClienteError("Correo inválido")

        if len(telefono) < 7:
            raise ClienteError("Teléfono inválido")

        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono

    def mostrar_datos(self):

        print("Nombre:", self.nombre)
        print("Correo:", self.correo)
        print("Teléfono:", self.telefono)