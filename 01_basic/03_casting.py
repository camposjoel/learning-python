# Casting de tipos de datos en Python

print("Conversión de tipos")
print(type(int("25"))) # Convierte una cadena a entero

print(int("100") + 20)
print("100" + str(20))

print(int(3.1416)) # Convierte un float a entero (trunca la parte decimal)
print(float("3.1416")) # Convierte una cadena a float

print(bool(1)) 
print(bool(0)) # Solo el 0 es False
print(bool(-1)) # Cualquier número distinto de cero es True

print(bool("")) # False
print(bool(" ")) # True
