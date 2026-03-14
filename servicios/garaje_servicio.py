from modelos.vehiculo import Vehiculo

class GarajeServicio:
    def __init__(self):
        self.vehiculos = []

    def agregar_vehiculo(self, placa, marca, propietario):
        # Verificar que los campos no estén vacíos
        if not placa or not marca or not propietario:
            raise ValueError("Todos los campos son obligatorios.")
        
        # Verificar que la placa no esté duplicada
        for v in self.vehiculos:
            if v.placa.upper() == placa.upper():
                raise ValueError(f"Ya existe un vehículo con la placa '{placa}'.")
        
        vehiculo = Vehiculo(placa.upper(), marca, propietario)
        self.vehiculos.append(vehiculo)
        return vehiculo

    def listar_vehiculos(self):
        return self.vehiculos

    def total_vehiculos(self):
        return len(self.vehiculos)
