# ENTRADA DE USUARIO
# La función input() permite al usuario ingresar datos a través de la consola.

nombre = input("¿Cuál es tu nombre?: ")
print(f"Hola, {nombre}!, que tal!")

age = input("¿Cuántos años tienes?: ")
age = int(age)
print(f"Tienes {age} años")

print("Obtener múltiples valores a la vez")
country, city = input("¿En qué país y ciudad vives?\n").split()

print(f"Vives en {country}, {city}")
