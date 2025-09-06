###
# Sets
# Es una colección desordenada de elementos únicos.
###

my_set = {1, 2, 3, 4, 5}

# Añadir elementos
my_set.add(1)
my_set.add(2)
my_set.add(6)

# Añadir múltiples elementos
my_set.update([7, 8, 9])

# Eliminar elementos
my_set.remove(1)

print(my_set)

my_set2 = {"a", "b", "c", "d", "e"}

# Operaciones de conjuntos
union = my_set.union(my_set2)
print("Union:", union) 