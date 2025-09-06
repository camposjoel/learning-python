# range()
# Permite crear un secuencia de números. Puede ser útil para for, y otros casos

print("**** range ****")

# Generando una secuencia del 0 al 9
# for num in range(10):
  # print(num)

# range(inicio, fin)
# for num in range(5, 10):
  # print(num)

# range(inicio, fin, paso)
# for num in range(0, 100, 5):
#   print(num)

# range con paso negativo
for num in range(10, 0, -1):
  print(num)

list_of_nums = list(range(10))
print(list_of_nums)

for _ in range(5):
  print("hacer algo cinco veces")