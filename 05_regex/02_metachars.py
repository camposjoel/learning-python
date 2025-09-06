###
# Meta caracteres
# Los metacaracteres son simbolos especiales con significado
# específicos en las expresiones regulares
###

import re

# 1. El punto (.)
# Coincidir con cualquier caracter excepto una nueva linea
text = "Hola mundo, H0la de nuevo, H$la otra vez"
pattern = "H.la"
found = re.findall(pattern, text)
if found:
    print(found)
else:
    print("No se ha encontrado el patrón")

# 2. La diagonal invertida (\)
# Excluir el significado especial de un metacaracter
text = "La casa es blanca, y el coche es negro."
pattern = r"\."
found = re.findall(pattern, text)
print(found)

# 3. Coincidencia con un dígito[0-9] (\d)
text = "El número de teléfono es 123456789"
found = re.findall(r"\d{9}", text) #{9} cuantificador de 9 dígitos
print(found)

# Ejemplo detectar numero con numero de codigo de pais México +52
text = "El numero de telefono es +52 0123456789 Adios."
pattern = r"\+52 \d{10}"
found = re.search(pattern, text)
if found:
    print(f"Encontré el número de teléfono {found.group()}")

# 4. Coincidencia con cualquier caracter alfanumerico (a-z, A-Z, 0-9, _) (\w)
text = "campos_joel_2025"
pattern = r"\w"
found = re.findall(pattern, text)
print(found)


# 5. Coincidencia con cualquier espacio en blanco (espacio, tabulación, salto de línea)
text = "Hola mundo\nHello World\t!"
pattern = r"\s"
found = re.findall(pattern, text)
print(found)


# 6. Coincide con el principio de una cadena (^)
username = "@123_name"
pattern = r"^\w"
found = re.search(pattern, username)
if found:
    print("El nombre de usuario es válido")
else:
    print("El nombre de usuario no es valido")

# 7. Coincide con final de una cadena ($)
text = "Hola mundo"
pattern = r"mundo$"
valid = re.search(pattern, text)
if valid: print("La cadena es válida")
else: print("La cadena no es válida")

# ejemplo: Validar que un correo sea de Gmail
text = "joelcampos@gmail.com"
pattern = r"^\w+@gmail.com$"
valid = re.search(pattern, text)

if valid: print("El correo es gmail!")
else: print("El correo no es válido")


# 8. Coincide con el principio o final de una palabra (\b)
text = "casa casada casado cosa cosas casa"
pattern = r"\bc.sa\b"
found = re.findall(pattern, text)
print(found)


# 9. Coincide con una opcion u otra (|)
text = "platano, manzana, aguacate, palta, pera"
pattern = r"plata|aguacate|p..a"
matches = re.findall(pattern, text)
print("Frutas encontradas:", matches)
