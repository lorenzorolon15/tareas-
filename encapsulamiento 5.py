class Estudiante:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.notas = []  #vacío

    def agregar_nota(self, nota):
        """Añade una nueva nota a la lista, validando que sea un número lógico."""
        if 0 <= nota <= 10:
            self.notas.append(nota)
            print(f"Nota {nota} agregada  a {self.nombre}.")
        else:
            print("Error: no está entre 0 y 10.")

    def calcular_promedio(self):
        """Calcula el promedio de las notas guardadas."""
        if not self.notas:  # Si la lista está vacía
            return 0
        
        suma_total = sum(self.notas)
        promedio = suma_total / len(self.notas)
        return promedio

    def mostrar_perfil(self):

        print(f"Estudiante: {self.nombre}")
        print(f"Edad:       {self.edad} años")
        print(f"Notas:      {self.notas}")
        print(f"Promedio:   {self.calcular_promedio():.2f}")

# --- Pruebas ---

# Creamos al estudiante
alumno = Estudiante("Martin Martinez", 20)

# Agregamos algunas notas
alumno.agregar_nota(9)
alumno.agregar_nota(8.5)
alumno.agregar_nota(10)

# Mostramos el resultado
alumno.mostrar_perfil()
