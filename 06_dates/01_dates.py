
# Trabajando con fechas y horas en Python
from datetime import datetime, timedelta
import locale

locale.setlocale(locale.LC_TIME, 'es_MX.UTF-8')

# 1. Obtner la fecha y hora actual
now = datetime.now()
print(f"Fecha y hora actual: {now}")

# 2. Crear una fecha y hora específica
specific_date = datetime(2025, 9, 16, 12, 0)
print(f"Fecha y hora específica: {specific_date}")

# 3. Formatear fechas y horas
# Método strftime() para formatear fechas
# Se pasa el objeto datetime y el formato deseado
format_date = now.strftime("%d/%m/%Y %H:%M:%S")
format_date2 = now.strftime("%d/%B/%Y")
print(f"Fecha formateada: {format_date}")
print(f"Fecha formateada 2: {format_date2}")

# 4. Operaciones con fechas
yesterday = now - timedelta(days=1)
print(f"Ayer fue: {yesterday}")

# 5. Obtener componentes individuales de una fecha
year = now.year
month = now.month
day = now.day
print(f"Año: {year}, Mes: {month}, Día: {day}")

# 6. Calcular la diferencia entre dos fechas
date1 = datetime(2023, 1, 1)
date2 = datetime(2024, 1, 1)
difference = date2 - date1
print(f"Diferencia entre {date2.date()} y {date1.date()} es de {difference.days} días")