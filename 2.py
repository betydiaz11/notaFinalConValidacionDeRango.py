# Programa 2: Nota final con validación de rango (0-100)
def calcular_nota():
    try:
        parciales = float(input("Nota parciales (0-100): "))
        proyecto = float(input("Nota proyecto (0-100): "))
        examen = float(input("Nota examen final (0-100): "))

        if (0 <= parciales <= 100) and (0 <= proyecto <= 100) and (0 <= examen <= 100):
            calificacion = (parciales * 0.4) + (proyecto * 0.3) + (examen * 0.3)
            print(f"La calificación final es: {calificacion:.1f}\n")
        else:
            print("Error: las notas deben estar entre 0 y 100\n")

    except ValueError:
        print("Error: Ingresa valores numéricos.\n")

if __name__ == "__main__":
    calcular_nota()