###
# Listas Métodos
# Los métodos más importantes para trabajar con listas
###

lista = [1, 2, 3, 4, 5]
lista.append(6) # Agrega un elemento al final
print(lista)

lista.insert(1, 15) # Agrega un elemento en el indice indicado en el primer argumento
print(lista)

lista.extend([7, 8]) # Agrega elementos al final de la lista
print(lista)

# Eliminar elementos de la lista
lista.remove(15) # Elimina la primera aparición de la lista
print(lista)

# Elimina el último elemento de la lista o el del indice indicado en el argumento
lista.pop()
print(lista)

lista.clear() # Eliminar todos los elementos de la lista
print(lista)


# Eliminar un rango de elementos
lista = ["🐼", "🐨", "🐶", "🐱"]
print(lista)
del lista[1:3]
print(lista)


# Métodos útiles
print("\nOrdernar lista - modificando la lista")
numbers = [3, 10, 2, 8, 99, 101]
numbers.sort() # Modifica lista
print("numbers:", numbers)

print("\nOrdernar lista - creando nueva lista")
numbers = [3, 10, 2, 8, 99, 101]
sorted_numbers = sorted(numbers) # Regresa una lista ordenada
print("sorted_numbers:", sorted_numbers)


print("Ordenar una lista de strings si son todas minúsculas")
frutas = ["manzana", "pera", "limón", "pera", "melon"]
sorted_frutas = sorted(frutas)
print(sorted_frutas)

print("Ordenar una lista de strings si algunos elementos son mayusculas")
frutas = ["manzana", "Pera", "Limón", "pera", "Melon"]
frutas.sort(key=str.lower)
print(sorted_frutas)