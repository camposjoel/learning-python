###
# Bucles (for)
# Permite ejecutar un bloqude código repetidamente mientras ITERA un iterable o una lista
###

print("Bucle for:")

# Iterar una lista
frutas = ["Sandia", "Manzana", "Banana", "Mandarina"]
for fruta in frutas:
  print(fruta)

print("===========================")
# Iterar sobre cualquier cosa que se iterable
cadena = "ejemplo"
for caracter in cadena:
  print(caracter)

print("===========================")
# enumerate()
for idx, value in enumerate(frutas):
  print(f"El índice es {idx} y la fruta es {value}")

print("===========================")
# Bucles anidados
letras = ["A", "B", "C"]
numeros = [1, 2, 3]

for letra in letras:
  for numero in numeros:
    print(f"{letra}{numero}")

print("===========================")
# list comprehensions
animales = ["perro", "gato", "pez", "raton", "paloma"]
animales_mayus = [animal.upper() for animal in animales]
print(animales_mayus)