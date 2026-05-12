import logging
from abc import ABC, abstractmethod

# 1. CONFIGURACIÓN DEL ARCHIVO DE LOGS 
logging.basicConfig(
    filename='registro_eventos.log', 
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# 2. EXCEPCIONES PERSONALIZADAS [cite: 17, 19]
class SoftwareFJException(Exception):
    """Clase base para excepciones del sistema."""
    pass

class ErrorValidacionDatos(SoftwareFJException):
    """Error cuando los datos del cliente son inválidos."""
    pass

class ErrorReserva(SoftwareFJException):
    """Error cuando la reserva no cumple los parámetros de negocio."""
    pass

# 3. CLASES BASE Y ABSTRACCIÓN [cite: 21, 23]
class EntidadSistema(ABC):
    @abstractmethod
    def mostrar_identidad(self):
        pass

class Servicio(EntidadSistema, ABC):
    def __init__(self, nombre, precio_base):
        self.nombre = nombre
        self.precio_base = precio_base

    @abstractmethod
    def calcular_costo(self, cantidad):
        """Método polimórfico para cálculo de costos[cite: 24]."""
        pass

    def mostrar_identidad(self):
        return f"Servicio: {self.nombre}"

# 4. CLASE CLIENTE CON ENCAPSULACIÓN [cite: 22]
class Cliente(EntidadSistema):
    def __init__(self, id_cliente, nombre):
        # Validación estricta [cite: 12, 19]
        if not id_cliente or not nombre:
            raise ErrorValidacionDatos("ID y Nombre son campos obligatorios.")
        
        self.__id_cliente = id_cliente  # Atributo privado
        self.__nombre = nombre          # Atributo privado

    def mostrar_identidad(self):
        return f"Cliente: {self.__nombre} (ID: {self.__id_cliente})"

# 5. SERVICIOS ESPECIALIZADOS (Herencia y Polimorfismo) [cite: 10, 24]
class ReservaSalas(Servicio):
    # Método sobrecargado con parámetros opcionales [cite: 26, 27]
    def calcular_costo(self, horas, impuesto=0.19):
        return (self.precio_base * horas) * (1 + impuesto)

class AlquilerEquipos(Servicio):
    def calcular_costo(self, dias, descuento=0):
        return (self.precio_base * dias) - descuento

class AsesoriaEspecializada(Servicio):
    def calcular_costo(self, sesiones):
        return self.precio_base * sesiones

# 6. CLASE RESERVA CON MANEJO DE EXCEPCIONES [cite: 25]
class Reserva:
    def __init__(self, cliente, servicio, cantidad):
        self.cliente = cliente
        self.servicio = servicio
        self.cantidad = cantidad
        self.estado = "PENDIENTE"

    def procesar(self):
        try:
            print(f"--- Procesando: {self.servicio.nombre} para {self.cliente.mostrar_identidad()} ---")
            
            # Validación de parámetros [cite: 19]
            if self.cantidad <= 0:
                raise ErrorReserva("La cantidad/duración debe ser mayor a cero.")
            
            costo_final = self.servicio.calcular_costo(self.cantidad)
            self.estado = "CONFIRMADA"
            print(f"Resultado: {self.estado} | Total: ${costo_final:,.2f}")
            
        except ErrorReserva as e:
            self.estado = "FALLIDA"
            logging.error(f"Fallo en reserva: {e}") # Registro en archivo [cite: 31]
            print(f"Error Controlado: {e}")
        except Exception as e:
            self.estado = "ERROR_SISTEMA"
            logging.error(f"Error inesperado: {e}", exc_info=True)
            print(f"Ocurrió un error inesperado.")
        finally:
            # Uso de finally para garantizar el cierre del proceso [cite: 17]
            print(f"Fin del trámite. Estado: {self.estado}\n")

# 7. SIMULACIÓN DE 10 OPERACIONES [cite: 32]
def ejecutar_simulacion():
    # Instancias de servicios de Software FJ [cite: 10]
    sala = ReservaSalas("Sala de Juntas", 50000)
    pc = AlquilerEquipos("Laptop Workstation", 30000)
    asesor = AsesoriaEspecializada("Consultoría IT", 150000)

    # Lista de 10 casos (Válidos e Inválidos) [cite: 32]
    casos = [
        ("C01", "Ana Ruiz", sala, 3),        # 1. Válido
        ("", "Falla ID", pc, 2),             # 2. Inválido (Sin ID)
        ("C02", "Juan Roa", sala, -1),       # 3. Inválido (Cantidad negativa)
        ("C03", "Luis Gomez", asesor, 2),    # 4. Válido
        ("C04", "Marta Sosa", pc, 5),        # 5. Válido
        ("C05", "Pepe Jara", sala, 0),       # 6. Inválido (Cantidad cero)
        ("C06", "Elena Paz", asesor, 1),     # 7. Válido
        ("C07", "", asesor, 3),              # 8. Inválido (Sin nombre)
        ("C08", "Diego Gil", sala, 4),       # 9. Válido
        ("C09", "Sara Val", pc, 1),          # 10. Válido
    ]

    print("=== SISTEMA INTEGRAL DE GESTIÓN SOFTWARE FJ ===\n")

    for i, (cid, cnom, serv, cant) in enumerate(casos, 1):
        print(f"Operación #{i}:")
        try:
            # Intento de creación de cliente y reserva
            cliente_obj = Cliente(cid, cnom)
            reserva_obj = Reserva(cliente_obj, serv, cant)
            reserva_obj.procesar()
        except ErrorValidacionDatos as ev:
            logging.error(f"Error en datos: {ev}")
            print(f"Error de validación: {ev}\n")
        except Exception as e:
            logging.error(f"Error crítico: {e}")
            print(f"Operación saltada por error crítico.\n")

    print("=== FIN DE LA SIMULACIÓN. REVISE 'registro_eventos.log' ===")

if __name__ == "__main__":
    ejecutar_simulacion()