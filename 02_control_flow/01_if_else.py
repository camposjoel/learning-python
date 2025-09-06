###
# SENTENCIAS CONDICIONALES
# Permiten ejecutar bloques de código solo si se cumples ciertas condiciones
###

import os

os.system("clear")

print("Sentencia simple condicional")

edad = 16
if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")


print("Sentencia condicional con elif")

nota = 7
if nota >= 9:
    print("Sobresaliente!")
elif nota >= 7:
    print("Notable!")
elif nota >= 5:
    print("Aprobado!")
else:
    print("No esta calificado!")


print("\nCondiciones múltiples")
edad = 17
tiene_licencia = True

if edad >= 18 and tiene_licencia:
    print("Puedes conducir 🫡")
else:
    print("Llamen a la policia 🚨")

es_fin_de_semana = False
if not es_fin_de_semana:
    print("A codear!")

numero = 5
if numero:
    print("Se evalua si numero tiene valor por eso entra a la condición")

nombre = ""
if nombre:
  print("Entraria a esta condición si la variable no es vacía")