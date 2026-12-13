import matplotlib.pyplot as plt
import pandas as pd

datos = {
    'edad': [25, 34, 45, 23, 52, 31, 40, 29],
    'ciudad': ['Madrid', 'Madrid', 'Barcelona', 'Madrid', 'Valencia', 'Barcelona', 'Madrid', 'Valencia'],
    'gasto': [120, 250, 300, 90, 400, 180, 320, 150]
}

df = pd.DataFrame(datos)
medias = df.groupby('ciudad')['gasto'].mean()
print(medias)

colores = ['#2E86C1', '#28B463', '#F39C12']
medias.plot(kind='bar', color=colores)
plt.title('Proyecto 1 - Gasto medio por ciudad')
plt.ylabel('Gasto medio (€)')
plt.xticks(rotation=0)
plt.grid(axis='y', alpha=0.3)
plt.show()
