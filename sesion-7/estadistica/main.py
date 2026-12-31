import pandas as pd
import scipy.stats as st

df = pd.read_csv('entregas.csv')

vehiculos_electricos = df[df['vehiculo'] == 'Electrica']["minutos"]
vehiculos_tradicionales = df[df['vehiculo'] == 'Tradicional']["minutos"]

print(f"Vehículos eléctricos: {vehiculos_electricos.mean():.2f} minutos")
print(f"Vehículos tradicionales: {vehiculos_tradicionales.mean():.2f} minutos")

ic = st.t.interval(
    0.95,
    len(vehiculos_electricos) - 1,
    loc=vehiculos_electricos.mean(),
    scale=st.sem(vehiculos_electricos)
)

print(f"Intervalo de confianza para vehículos eléctricos: {ic[0]:.2f} - {ic[1]:.2f} minutos")

p_value = st.ttest_ind(vehiculos_electricos, vehiculos_tradicionales)

print(f"Valor p: {p_value.pvalue:.4f}")


ic = st.t.interval(
    0.95,
    len(vehiculos_tradicionales) - 1,
    loc=vehiculos_tradicionales.mean(),
    scale=st.sem(vehiculos_tradicionales)
)

print(f"Intervalo de confianza para vehículos tradicionales: {ic[0]:.2f} - {ic[1]:.2f} minutos")