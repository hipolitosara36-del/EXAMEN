from abc import ABC, abstractmethod

class Empleado(ABC):
    def __init__(self, RFC:float, apellidos:str, nombres:str):
        self._RFC = RFC
        self._apellidos = apellidos
        self._nombres = nombres

    @abstractmethod
    def calcular_sueldo_neto(self):
        pass

    def mostrar_informacion(self):
        return f"RFC: {self._RFC}, Nombre: {self._nombres} {self._apellidos}"

class EmpleadoVendedor(Empleado):
    def __init__(self, RFC, apellidos, nombres, montovendido, tasacomision):
        super().__init__(RFC, apellidos, nombres)
        self.montovendido = montovendido
        self.tasacomision = tasacomision

    def ingresos(self):
        return self.monto_vendido * self.tasa_comision

    def bonificacion(self):
        ingresos = self.calcular_ingresos()
        if self.monto_vendido <= 1000:
            return 0
        elif self.monto_vendido <= 5000:
            return ingresos * 0.05
        else:
            return ingresos * 0.10
    