#WILLIAM A MEJIA S
#GRUPO 213022-591
#MATERIA: FUNDAMENTOS DE PROGRAMACIÓN
#PROBLEMA #3 DE LA FASE 5 
# Matriz de películas
# Estructura: [Título, Año, Calificación, Género]
 


videoteca = [
    ["Interestelar", 2014, 8.7, "Ciencia ficción"],
    ["El origen", 2010, 8.8, "Ciencia ficción"],
    ["Coco", 2017, 8.4, "Animación"],
    ["Parasite", 2019, 8.5, "Suspenso"],
    ["Dune", 2021, 8.0, "Ciencia ficción"],
    ["Oppenheimer", 2023, 8.6, "Drama"],
    ["Barbie", 2023, 7.0, "Comedia"],
    ["Intensamente 2", 2024, 7.6, "Animación"]
]

# Función para contar los títulos que cumplen los criterios
def contar_titulos(matriz, calificacion_minima, anio_limite):
    contador = 0

    for pelicula in matriz:
        anio = pelicula[1]
        calificacion = pelicula[2]

        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador


# Función principal
def main():

    print("       VIDEOTECA DIGITAL")
   

    # Solicitar los criterios de búsqueda
    try:
        calificacion_minima = float(
            input("Ingrese la calificación mínima (1 a 10): ")
        )

        anio_limite = int(
            input("Ingrese el año mínimo de lanzamiento: ")
        )

        # Validación de los datos ingresados
        if not 1 <= calificacion_minima <= 10:
            print("Error: la calificación debe estar entre 1 y 10.")
            return

        if anio_limite <= 0:
            print("Error: ingrese un año válido.")
            return

        # Llamado a la función
        total = contar_titulos(
            videoteca, calificacion_minima, anio_limite
        )

        # Mostrar el resultado
        print("--------------------------------------")
        print("Total de títulos en la videoteca:", len(videoteca))
        print("Calificación mínima:", calificacion_minima)
        print("Año mínimo de lanzamiento:", anio_limite)
        print("Total de títulos que cumplen ambos criterios:", total)
        print("--------------------------------------")

    except ValueError:
        print("Error: debe ingresar valores numéricos válidos.")


# Ejecución del programa
if __name__ == "__main__":
    main()
