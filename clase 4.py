import pandas as pd

pd.read_csv("clase4.csv") #Genera un DataFrame
print (pd.read_csv("clase4.csv")) #Muestra el DataFrame

# Utilizando los datos del DataFrame, quiero saber:
# La sumatoria de los promedios de las Cal1 - Cal2 - Cal3

# Leer el archivo
df = pd.read_csv("clase4.csv")

# Mostrar estadísticos descriptivos
print(df.describe())

# Calcular promedios individuales de cada columna
prom_cal1 = df["cal1"].mean()
prom_cal2 = df["cal2"].mean()
prom_cal3 = df["cal3"].mean()

# Sumatoria de promedios
sumatoria = prom_cal1 + prom_cal2 + prom_cal3

# Promedio general de los tres promedios
promedio_general = sumatoria / 3

print(f"Sumatoria de promedios: {sumatoria:.2f}")
print(f"Promedio general de cal1, cal2 y cal3: {promedio_general:.2f}")