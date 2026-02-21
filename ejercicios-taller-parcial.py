# Taller Parcial – Programación en Lenguajes Informáticos
# Curso: 4_SIN_G2
# Integrantes: Angelly de los Reyes Pacheco, Daniel Mendoza Brieva
# Parte 2 – Ejercicios Prácticos del 1 al 5



# Ejercicio 1 – Variables y operaciones
nombre  = input("Ingrese su nombre: ")
edad    = int(input("Digite su edad: "))
salario = float(input("Digite su salario: "))

print("Su nombre es:", nombre)
print("Su edad en 5 años será:", edad + 5)
print("Su salario con un aumento del 10 porciento sería: $", round(salario * 1.10, 2))


# Ejercicio 2 – Condicional
nota = float(input("\nIngrese su nota para verificar si aprobó o reprobó: "))

if nota >= 3.0:
    print("Aprobado")
else:
    print("Reprobado")


# Ejercicio 3 – Ciclo

print("\n Los números del 1 al 10 son:")
for numero in range(1, 11):
    print(numero)


# Ejercicio 4 – Listas
numeros = [45, 12, 78, 3, 56]

print("\nLista:", numeros)
print("Mayor:", max(numeros))
print("Menor:", min(numeros))
print("Promedio:", sum(numeros) / len(numeros))


# Ejercicio 5 – Función: área de un triángulo

def area_triangulo(base, altura):
    return (base * altura) / 2

base    = float(input("\nIngrese la base del triángulo: "))
altura  = float(input("Ingrese la altura del triángulo: "))
print("El área calculada del triangulo es:", area_triangulo(base, altura))
