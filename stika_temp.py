from pathlib import Path
import csv
import matplotlib.pyplot as plt
from datetime import datetime 

# Descargar datos
# Archivos CSV

# 1 Llamar al archivo csv Path()
path = Path('weather_data/sitka_weather_2021_simple.csv')

# 2 Leer el archivo con Path() otra vez  y separarlos por lineas
lines = path.read_text().splitlines()

# 3 crear un archivo de lectura d el CSV
reader = csv.reader(lines)

# 4 Leer la cebezera del CSV
header_row = next(reader)

# Mostrar cada encabezado; enumerate() devuelve cada indice y valor
for index, column_header in enumerate(header_row):
    print(index, column_header)

# Recorrer los valores de la columna 2, 4 y 5
dates, hihgs, lows = [], [], []
for row in reader:
    current_date = datetime.strptime(row[2], '%Y-%m-%d')
    hihg = int(row[4])
    low = int(row[5])
    dates.append(current_date)
    hihgs.append(hihg)
    lows.append(low)
print(hihgs)

# Trazar un grafico
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()

# Trazo n1
ax.plot(dates ,hihgs, color='red', alpha=0.5)
# Trazo #2
ax.plot(dates ,lows, color='blue', alpha=0.5)
# Trazar un sombreado
ax.fill_between(dates, hihgs, lows, facecolor='blue', alpha=0.1)

# Estilo y formarto del grafico
ax.set_title('Temperaturas altas', fontsize='14')
ax.set_xlabel('', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel('Temperatura (F)', fontsize=16)
ax.tick_params(labelsize=16)

plt.show()

# print(header_row)
