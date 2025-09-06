###
# LISTAS
# Secuencia mutables de elementos, pueden contener elementos de diferentes tipos.
###

# Creación de listas
print("Crear listas")
lista1 = [1, 2, 3, 4, 5] # lista de enteros
lista2 = ["manzanas", "peras", "melón"] # lista de strings
lista3 = [1, "hola", 3.14, True] # lista de tipos mixtos
lista_vacia = []
lista_de_listas = [[1, 2], [3, 4]]
matrix = [[1,2], [3,4], [5,6]]

print(lista1)
print(lista2)
print(lista3)
print(lista_vacia)
print(lista_de_listas)
print(matrix)

# Acceso a elementos por índice
print("\nAcceso a elementos por índice")
print(lista2[0])
print(lista2[1])
print(lista2[-1])

print("lista_de_lista", lista_de_listas[1][0])

# Slicing
print(lista1[1:4])
print(lista1[:3])
print(lista1[-3:])
print(lista1[:]) # esto es un copia

# [desde:hasta:paso]
print(lista1[::2]) #devuelve la lista con indices pares
print(lista1[::-1]) #devuelve la lista invertida


# Modificar un lista
lista1[0] = 10
print(lista1)

# Agregar elementos a una lista
print("\nAgregar elementos a una lista")
lista1 = [1, 2, 3]

# forma larga y menos eficiente
lista1 = lista1 + [4, 5 , 6]
print(lista1)

# forma corta y más eficiente
lista1 += [4, 5, 6]
print(lista1)


# Obtener la longitud de una lista
longitud = len(lista1)
print("Longitud de la lista:", longitud)
