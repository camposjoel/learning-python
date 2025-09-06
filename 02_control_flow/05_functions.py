###
# Funciones
# Bloques de código reutilizables y parametrizables para hacer tareas especificas
###

"""
Definición de una función

def nombre_de_la_funcion(parametro1, parametro2, ...):
    # docstring
    # cuerpo de la funcion
    return valor_de_retorno # opcional
"""

# Ejemplo de una función para imprimir algo en consola
def saluda():
    print("Hola mundo!")

saluda()

# Ejemplo de una función con parámetro
def saludar_a(nombre):
    print(f"Hola, {nombre}")

saludar_a("Joel")
saludar_a("Alfredo")

# Funciones con más parámetros
def sumar(a, b):
    suma = a + b
    return suma

result = sumar(5, 10)
print("El resultado es:", result)


# Documentar las funciones con docstring
def restar(a, b):
    """Resta dos números y devuelve el resultado"""
    resta = a - b
    return resta

print(restar.__doc__)

# Parámetros por defecto
def multiplicar(a, b = 2):
    return a * b

print("multiplicar:", multiplicar(3))


# Argumentos por posición
def describir_persona(nombre, edad, sexo):
    print(f"Soy {nombre}, tengo {edad} años y soy {sexo}")

# Parámetros son posicionales
describir_persona("joel", 30, "h")
describir_persona("H", "joel", 31)

# Argumentos por clave
# parámetros nombrados
describir_persona(sexo="Default", nombre="Campos", edad=25)
describir_persona(sexo="Hombre", nombre="Joel", edad=31)

# Argumentos de longitud variable (*args)
def sumar_numeros(*args):
    suma = 0
    for numero in args:
        suma += numero
    return suma

print(sumar_numeros(1, 2, 3, 4, 5))
print(sumar_numeros(10, 20, 30, 40, 50))


# Argumentos de clave-valor variable (**kwargs)
def mostrar_informacion_de(**kwargs):
    for clave, valor in kwargs.items():
        print(f"{clave}: {clave}")

mostrar_informacion_de(nombre="joel", edad=31, sexo="H")
mostrar_informacion_de(name="campos", work_age=5, country="MX")