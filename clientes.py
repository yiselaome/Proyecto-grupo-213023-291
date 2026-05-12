from Entidades import EntidadBase
from excepciones import ErrorValidacionDatos

class Cliente(EntidadBase):
    def __init__(self, id_cliente, nombre, email):
        if not id_cliente or not nombre:
            raise ErrorValidacionDatos("ID y Nombre son obligatorios")
        self.__id_cliente = id_cliente # Privado
        self.__nombre = nombre         # Privado
        self.email = email
    def describir(self):
        return f"Cliente: {self.__nombre}"