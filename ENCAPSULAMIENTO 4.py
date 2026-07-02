class Libro:
    def __init__(self, titulo, autor, adp):
        self.titulo = titulo
        self.autor = autor
        self.adp = adp

    def obtener_descripcion(self):
        "Devuelve un texto con la información básica del libro."
        return f"Libro: {self.titulo} | Autor: {self.autor} | Publicado: {self.adp}"

    def es_clasico(self):
        """
        Determina si es clásico comparando contra el año actual (2026).
        Un libro es clásico si tiene más de 50 años.
        """
        anio_actual = 2026  # Definido manualmente
        if (anio_actual - self.adp) > 50:
            return True
        else:
            return False



# Libro viejo
libro_viejo = Libro("100 años de soledad", "GGM", 1967)

# Libro actual
libro_nuevo = Libro("Blanco nocturno", "Ricrdo Piglia", 2010)

# Pruebas de impresión
print(libro_viejo.obtener_descripcion())
print(f"¿Es clásico?: {'Sí' if libro_viejo.es_clasico() else 'No'}")

print(libro_nuevo.obtener_descripcion())
print(f"¿Es clásico?: {'Sí' if libro_nuevo.es_clasico() else 'No'}")
