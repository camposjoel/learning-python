# Variables en Python

name = "Joel"
age = 30
height = 1.75
is_student = False

print("Name:", name)

# Tipado dinámico, el tipo de dato se determina en tiempo de ejecución
name = 42  # Ahora 'name' es un entero
print("Name:", name)

# Python no realiza conversiones de tipo automáticas
# print(10 + "2")

# f-strings para formateo de cadenas
print(f"Age: {age}, Height: {height}, Is Student: {is_student}")

# No se recomienda esta forma de asignar valores
a, b, c = 1, 2.5, "Hello"

# Convenciones de nombres de variables en Python
my_variable = 10 #snake_case - ok
variable = 15 # ok
MyVariable = 20 #PascalCase - no muy común
MY_CONSTANT = "OK" #Mayúsculas con guiones bajos para constantes

