###
# BOOLEANOS
# Contienen valores verdadero (True) o false (False)
###

print("Valores defecto de booleanos:")
print(True)
print(False)

# Operadores de comparación: devuelven un valor booleano
print("\nOperadores de comparación:")
print("5 > 3:", 5 > 3)
print("5 < 3:", 5 < 3)
print("5 == 5:", 5 == 5)
print("5 != 3:", 5 != 3)
print("5 >= 3:", 5 >= 3)
print("5 <= 3:", 5 <= 3)

print("\nComparación de cadenas:") 
print("'manzana' < 'pera':", "manzana" < "pera") # True
print("'Hola' == 'hola'", "Hola" == "hola") # False
# Las cadenas se ordenan de manera lexicografica

print("\nCondición ternaria")
# Froma concisa de un if-else en una línea de código
edad = 17
mensaje = "Es mayor de edad" if edad >= 18 else "Es menor de edad"