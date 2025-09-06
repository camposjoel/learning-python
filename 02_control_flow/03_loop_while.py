###
# Bucles (while)
# Permiten ejecutar un bloque de código repetidamente mientras se cumpla una condición
###

print("Bucle while:")

contador = 0

while contador <= 5:
  print(contador)
  contador += 1

# utilizando break, para romper el bucle
while True:
  print(contador)
  contador += 1
  if contador == 10:
    break

# utilizando 'continue', lo que hace es saltar la iteración actual y continuar con el bucle
contador = 0
while contador < 10:
  contador += 1
  if contador % 2 == 0:
    continue
  print(contador)

