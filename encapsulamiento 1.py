#Crea una clase llamada Auto que tenga los siguientes atributos:
#marca, modelo y año. Implementa un método que muestre la información del coche
#en un formato legible.


class Auto:
    def __init__(self, marca, modelo, adf):
        """Método constructor para inicializar los atributos."""
        self.marca = marca
        self.modelo = modelo
        self.adf = adf

    def mostrar_info(self):
        """Método para imprimir la información de forma legible."""
        print(f"--- Información del Vehículo ---")
        print(f"Marca:  {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Adf:    {self.adf}")

mi_auto = Auto("Fiat", "Cronos", 2024)
mi_auto.mostrar_info()
