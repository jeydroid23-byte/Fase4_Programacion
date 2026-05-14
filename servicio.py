from abc import ABC, abstractmethod
from excepciones import ServicioError


class Servicio(ABC):

    def __init__(self, nombre, precio):

        if precio <= 0:
            raise ServicioError("El precio debe ser mayor que 0")

        self.nombre = nombre
        self.precio = precio

    @abstractmethod
    def calcular_costo(self):
        pass


class ReservaSala(Servicio):

    def __init__(self, nombre, precio, horas):

        super().__init__(nombre, precio)

        if horas <= 0:
            raise ServicioError("Las horas deben ser mayores que 0")

        self.horas = horas

    def calcular_costo(self):

        return self.precio * self.horas


class AlquilerEquipo(Servicio):

    def __init__(self, nombre, precio, dias):

        super().__init__(nombre, precio)

        if dias <= 0:
            raise ServicioError("Los días deben ser mayores que 0")

        self.dias = dias

    def calcular_costo(self):

        return self.precio * self.dias


class Asesoria(Servicio):

    def __init__(self, nombre, precio, sesiones):

        super().__init__(nombre, precio)

        if sesiones <= 0:
            raise ServicioError("Las sesiones deben ser mayores que 0")

        self.sesiones = sesiones

    def calcular_costo(self):

        return self.precio * self.sesiones