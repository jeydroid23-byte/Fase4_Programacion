from cliente import Cliente
from servicio import ReservaSala, AlquilerEquipo, Asesoria
from reserva import Reserva

from excepciones import ClienteError, ServicioError, ReservaError


def guardar_log(mensaje):

    with open("logs.txt", "a") as archivo:
        archivo.write(mensaje + "\n")


print("SISTEMA DE GESTIÓN SOFTWARE FJ")


# CLIENTE VÁLIDO

try:

    cliente1 = Cliente("Carlos", "carlos@gmail.com", "3001234567")

    cliente1.mostrar_datos()

except ClienteError as error:

    print("Error:", error)

    guardar_log(str(error))


# CLIENTE INVÁLIDO

try:

    cliente2 = Cliente("", "correomal", "123")

except ClienteError as error:

    print("Error:", error)

    guardar_log(str(error))


# SERVICIO VÁLIDO

try:

    servicio1 = ReservaSala("Sala VIP", 50000, 3)

    print("\nCosto servicio:", servicio1.calcular_costo())

except ServicioError as error:

    print("Error:", error)

    guardar_log(str(error))


# SERVICIO INVÁLIDO

try:

    servicio2 = AlquilerEquipo("Computador", -1000, 2)

except ServicioError as error:

    print("Error:", error)

    guardar_log(str(error))


# RESERVA VÁLIDA

try:

    reserva1 = Reserva(cliente1, servicio1, 3)

    reserva1.confirmar_reserva()

    reserva1.mostrar_reserva()

except ReservaError as error:

    print("Error:", error)

    guardar_log(str(error))


# RESERVA INVÁLIDA

try:

    reserva2 = Reserva(cliente1, servicio1, 0)

except ReservaError as error:

    print("Error:", error)

    guardar_log(str(error))


# OTRA ASESORÍA

try:

    servicio3 = Asesoria("Asesoría Python", 80000, 2)

    reserva3 = Reserva(cliente1, servicio3, 2)

    reserva3.confirmar_reserva()

    reserva3.mostrar_reserva()

except Exception as error:

    print("Error general:", error)

    guardar_log(str(error))


finally:

    print("\nEl sistema sigue funcionando correctamente.")