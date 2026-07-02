class Persona:
    def __init__(self, nombre, edad, sexo):
        """Método constructor para inicializar los atributos."""
        self.nombre = nombre
        self.edad = edad
        self.sexo = sexo

    def cambiar_edad(self, nueva_edad):
        """Método para actualizar la edad de la persona."""
        if nueva_edad > 0:
            self.edad = nueva_edad
            print(f"Edad cambio {self.edad} años.")
        else:
            print("Error.")

    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad:   {self.edad}")
        print(f"Sexo:   {self.sexo}")

# 1. Creamos a la persona
persona1 = Persona("Enrique", 67, "M")
persona1.mostrar_info()

# 2. Cambia la edad
persona1.cambiar_edad(68)

#info actualizada
persona1.mostrar_info()
