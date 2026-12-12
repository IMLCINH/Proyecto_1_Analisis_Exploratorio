import pandas as pd
import matplotlib.pyplot as plt

# Proyecto 1 - Análisis Exploratorio
# Datos de clientes de ejemplo

datos = {
    'edad': [25, 34, 45, 23, 52, 31, 40, 29],
    'ciudad': ['Madrid', 'Madrid', 'Barcelona', 'Madrid', 'Valencia', 'Barcelona', 'Madrid', 'Valencia'],
    'gasto': [120, 250, 300, 90, 400, 180, 320, 150]
}

df = pd.DataFrame(datos)

print("Primeras filas:")
print(df.head())

print("\nResumen:")
print(df.describe())

print("\nGasto medio por ciudad:")
print(df.groupby('ciudad')['gasto'].mean())

# Gráfico
df.groupby('ciudad')['gasto'].mean().plot(kind='bar')
plt.title('Gasto medio por ciudad')
plt.ylabel('Euros')
plt.show()
