###
# Expresiones regulares
# Las expresiones regulares son una secuencia de caracteres que forman un patrón de búsqueda
###

""" Por qué aprender REGEX
- Búsqueda avanzada: Encontrar patrones específicos en textos grandes de forma rápida y precisa.
- Validación de datos: Asegurar que los datos que ingresa un usuario como el email, teléfono etc.. 
  son correctos
- Manipulación del texto: Extraer, reemplazar y modificar partes de una cadena de texto fácilmente.
"""

# 1. Importar el módulo de expresiones regulares 're'
import re
# 2. Crear un patrón, que es una cadena de texto que describe lo que queremos encontrar
pattern = "Hola"
# 3. El texto donde queremos buscar
text = "Hola mundo"
# 4. Usar la función de busqueda de 're'
result = re.search(pattern, text)

if result:
    print("Se ha encontrado el patrón en el texto")
else:
    print("No se ha encontrado")

# .group() devuelve la cadena que coincide con el pattern
print("ocurrence:", result.group())

# .start() devuelve la posición inicial de la coincidencia
print("start:", result.start())

# .end() devuelve la posición final de la coincidencia
print("end:", result.end())


text = "Me gusta Python. Python es lo máximo. Aunque Python no es tan dificil, ojo con Python"
pattern = "Python"
matches = re.findall(pattern, text) # devuelve la lista de ocurrencias
print(matches) 

matches = re.finditer(pattern, text) # devuelve la lista de occurencias iterable
for match in matches:
    print(match.group(), match.start(), match.end())


### MODIFICADORES

# Los modificadores son opciones que se pueden agregar a un patrón para cambiar comportamiento
# re.IGNORECASE -> ignora las mayúsculas y minúsculas
text = "Todo el mundo dice que la IA nos va a quitar el trabajo. Pero la ia no es tan mala. Viva la Ia"
pattern = "IA"
found_id = re.search(pattern, text, re.IGNORECASE)


# Reemplazar texto
# .sub() -> reemplaza todas las coincidencias de un patrón en un texto

text = "Hola, mundo! Hola de nuevo. Hola otra vez."
pattern = "hola"
replacement = "Adiós"
new_text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
print(new_text)


# usar la barra invertida para anular el significado especial de un caracter como el punto
text = "Mi casa es grande. Y el coche pequeño."
pattern = r"\."
matches = re.findall(pattern, text)
print(matches)
