from abc import ABC, abstractmethod

class Empleado_j07(ABC):
    def __init__(self, RFC:float, apellidos:str, nombres:str):
        self._RFC = RFC
        self._apellidos = apellidos
        self._nombres = nombres

    @abstractmethod
    def calcular_sueldo(self):
        pass

    def mostrar_informacion(self):
        return f"RFC: {self._RFC}, Nombre: {self._nombres} {self._apellidos}"

class EmpleadoVendedor(Empleado_j07):
    def __init__(self, RFC, apellidos, nombres, montovendido, tasacomision):
        super().__init__(RFC, apellidos, nombres)
        self.montovendido = montovendido
        self.tasacomision = tasacomision

    def ingresos(self):
        return self.montovendido * self.tasacomision

    def bonificacion(self):
        ingresos = self.ingresos()
        if self.montovendido <= 1000:
            return 0
        elif self.montovendido <= 5000:
            return ingresos * 0.05
        else:
            return ingresos * 0.10
    def descuento(self):
        ingresos = self.ingresos()
        if ingresos < 1000:
            return ingresos *0.11
        else:
            return ingresos *0.15
    
    def calcular_sueldo(self):
        ingresos = self.ingresos()
        bonificacion=self.bonificacion()
        descuento=self.descuento()
        sueldo = ingresos + bonificacion - descuento
        if sueldo < 150:
            raise Exception("El sueldo calculado es menor al mínimo permitido $150")
        return sueldo

class EmpleadoPermanente(Empleado_j07):
    def __init__(self, RFC, apellidos, nombres, sueldo_base, numero_seguro):
        super().__init__(RFC, apellidos, nombres)
        self.sueldo_base=sueldo_base
        self.numero_seguro=numero_seguro

    def calcular_ingresos(self):
        return self.sueldo_base

    def calcular_descuento(self):
        return self.sueldo_base * 0.11

    def calcular_sueldo(self):
        ingresos = self.calcular_ingresos()
        descuento = self.calcular_descuento()
        sueldo = ingresos - descuento
        if sueldo < 150:
            raise Exception("El sueldo calculado es menor al mínimo permitido $150")
        return sueldo

empleados_j07 = [
    EmpleadoVendedor("RFC001", "Pérez", "Luis", 2000, 0.05),
    EmpleadoVendedor("RFC002", "Gómez", "Ana", 800, 0.05),
    EmpleadoPermanente("RFC003", "López", "Carlos", 3000, "SSN001"),
    EmpleadoPermanente("RFC004", "Díaz", "María", 100, "SSN002"), 
]

print("------------ Nómina de Empleados -------------")
for empleado in empleados_j07:
    try:
        informacion= empleado.mostrar_informacion()
        sueldo = empleado.calcular_sueldo()
        
        print(f"{informacion}, Sueldo Neto: ${sueldo:.2f}")

    except Exception as e:
        print(f"Error al calcular sueldo para {empleado._nombres} {empleado._apellidos}: {e}")

print("-"*50)