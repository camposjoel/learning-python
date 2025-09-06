###
# Tuplas
###

my_tuple = (1, 2, 3, 4, "Hola", True, 4)
print(my_tuple)
print(my_tuple.count(4))
print(my_tuple.index(4))

# Packing and unpacking

week_end = "Friday", "Saturday", "Sunday" # Packing
print("Weekend:", week_end)

fri, sat, sun = week_end # Unpacking
print("Unpacked:", fri, sat, sun)