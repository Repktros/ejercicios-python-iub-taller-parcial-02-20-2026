# Taller Parcial – Programacion en Lenguajes Informáticos
# Curso: 4_SIN_G2
# Integrantes: Angelly de los Reyes Pacheco, Daniel Mendoza Brieva
# Ejercicio Reto

notas = []

# Para solicitar las 5 notas y guardarlas en la lista previa
for i in range(1, 6):
    nota = float(input(f"Ingrese la nota #{i}: "))
    notas.append(nota)

# Para calcular el promedio de notas
promedio = sum(notas) / len(notas)

# Para mostrar los resultados del promedio y posterior mostrar si el estudiante aprobó o reprobó
print("\nSus notas ingresadas son:", notas)
print("Su promedio calculado es:", round(promedio, 2))

if promedio >= 3.0:
    print("El estado de su ciclo propedeutico es APROBADO")
else:
    print("El estado de su ciclo propedeutico es REPROBADO")
