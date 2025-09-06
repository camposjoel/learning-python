import re

# []: Coincide con cualquier caracter dentro de los corchetes
username = "und.erk1l_lr+"
pattern = r"^[\w._%+-]+$"
match = re.search(pattern, username)
if match: print("Username válido", match.group())
else: print("Username inválido")
