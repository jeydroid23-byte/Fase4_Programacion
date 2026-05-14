from excepciones import ReservaError


class Reserva:

    def __init__(self, cliente, servicio, duracion):

        if duracion <= 0:
            raise ReservaError("La duración debe ser mayor que 0")

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar_reserva(self):

        self.estado = "Confirmada"

    def cancelar_reserva(self):

        self.estado = "Cancelada"

    def mostrar_reserva(self):

        print("\n----- RESERVA -----")
        print("Cliente:", self.cliente.nombre)
        print("Servicio:", self.servicio.nombre)
        print("Duración:", self.duracion)
        print("Estado:", self.estado)
        print("Costo total:", self.servicio.calcular_costo())