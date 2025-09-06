###
# Dictionaries
# Los diccionarios son colleciones de pares clave-valor.
# Sirve para almacenar datos relacionados.
###

# Ejemplo tipico de un diccionario
persona = {
    "nombre": "Joel",
    "edad": 31,
    "es_estudiante": False,
    "calificaciones": [7, 8, 9],
    "socials": {
        "twitter": "@camposjoel",
        "github": "camposjoel"
    }
}

# para acceder a los valores
print(persona["nombre"])
print(persona["calificaciones"])
print(persona["socials"]["github"])

# cambiar valores
persona["nombre"] = "Campos"
persona["calificaciones"][2] = 10

print(persona)

# eliminar completamente una propiedad
del persona["edad"]
print(persona)

es_estudiante = persona.pop("es_estudiante")
print("es_estudiante", es_estudiante)
print(persona)

# sobreescribir un diccionario con otro diccionario
a = { "name": "Joel", "age": 30 }
b = { "name": "Campos", "is_student": True }

a.update(b)
print(a)


# comprobar si existe una propiedad "propiedad" in dict_variable
print("name" in persona)
print("nombre" in persona)

# obtener todas las claves
print("\nKeys:", persona.keys())

# obtener todas los valores
print("\nValues:", persona.values())

# obtener ambos clave y valor
print("\nItems:", persona.items())
