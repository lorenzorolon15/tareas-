class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        "Calcula el área"

        area = self.base * self.altura
        return area

    def calcular_perimetro(self):
        "Calcula el perímetro"
        perimetro = 2 * (self.base + self.altura)
        return perimetro

    def mostrar_dimensiones(self):
        print(f"Base:      {self.base}")
        print(f"Altura:    {self.altura}")
        print(f"Área:      {self.calcular_area()}")
        print(f"Perímetro: {self.calcular_perimetro()}")

# --- Ejemplo de uso ---

# Creamos un rectángulo de base 10 y altura 5
mi_rectangulo = Rectangulo(10, 5)

mi_rectangulo.mostrar_dimensiones()
