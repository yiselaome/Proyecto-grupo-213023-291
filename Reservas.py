import logging
from excepciones import ErrorReservaInvalida

class Reserva:
    def __init__(self, cliente, servicio, duracion):
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "PENDIENTE"

    def procesar(self):
        try:
            if self.duracion <= 0:
                raise ErrorReservaInvalida("Duración inválida")
            self.estado = "CONFIRMADA"
        except ErrorReservaInvalida as e:
            logging.error(f"Error: {e}")
            self.estado = "FALLIDA"
        finally:
            print(f"Trámite finalizado: {self.estado}")