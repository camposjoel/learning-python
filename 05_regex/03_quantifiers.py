###
# Quantifiers:
# Los cuantificadores se utilizan para especificar cuántas ocurrencias de un caracter
# o grupo de caracteres se deben encontrar en una cadena
###

import re

# *: Puede aparecer 0 o más veces
text = "aaaba"
pattern = r"a*"
matches = re.findall(pattern, text)
print("* -->", matches)

# +: Una o más veces
text = "dddd aaa ccc a bb aa"
pattern = r"a+"
matches = re.findall(pattern, text)
print("+ -->", matches)

# ?: Cero o una vez
text = "aaaabacb"
pattern = r"a?b"
matches = re.findall(pattern, text)
print("? -->", matches)

# {n}: Exactamente n veces
text = "aaaaaa aa aaaa" 
pattern = r"a{3}"
matches = re.findall(pattern, text)
print("{n} -->", matches)

# {n, m}; Entre n y m veces
text = "aaaaaa aa aaaa"
pattern = r"a{2,4}"
matches = re.findall(pattern, text)
print("{n, m} -->", matches)
# {n,}: Al menos n veces

