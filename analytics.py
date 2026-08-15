import pandas as pd


# Cargar los datos
data = pd.read_csv("auction_results.csv")


print("=== RESUMEN DEL DATASET ===")
print(f"Total de subastas: {len(data)}")


# Puja promedio
average_bid = data["winning_bid"].mean()

print(f"Puja ganadora promedio: ${average_bid:.2f}")


# Puja más alta
highest_bid = data["winning_bid"].max()

print(f"Puja más alta: ${highest_bid:.2f}")


# Puja más baja
lowest_bid = data["winning_bid"].min()

print(f"Puja más baja: ${lowest_bid:.2f}")


# ==============================
# GANADORES
# ==============================

print()
print("=== SUBASTAS GANADAS ===")

winner_counts = data["winner"].value_counts()

print(winner_counts)


# ==============================
# PROMEDIO POR CIUDAD
# ==============================

print()
print("=== PUJA PROMEDIO POR CIUDAD ===")

city_average = (
    data.groupby("city")["winning_bid"]
    .mean()
    .sort_values(ascending=False)
)

print(city_average.round(2))


# ==============================
# PROMEDIO POR INTERÉS
# ==============================

print()
print("=== PUJA PROMEDIO POR INTERÉS ===")

interest_average = (
    data.groupby("interest")["winning_bid"]
    .mean()
    .sort_values(ascending=False)
)

print(interest_average.round(2))