from Entidades import EntidadBase

class Servicio(EntidadBase):
    def __init__(self, nombre, precio_base):
        self.nombre = nombre
        self.precio_base = precio_base

class ReservaSalas(Servicio):
    def calcular_costo(self, horas, impuesto=0.19): # Sobrecarga [cite: 26]
        return (self.precio_base * horas) * (1 + impuesto)
    def describir(self): return f"Sala: {self.nombre}"

class AlquilerEquipos(Servicio):
    def calcular_costo(self, dias, descuento=0):
        return (self.precio_base * dias) - descuento
    def describir(self): return f"Equipo: {self.nombre}"

class AsesoriaEspecializada(Servicio):
    def calcular_costo(self, sesiones):
        return self.precio_base * sesiones
    def describir(self): return f"Asesoría: {self.nombre}"