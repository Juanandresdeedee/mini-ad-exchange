from dataclasses import dataclass
import csv
import random


@dataclass
class Advertiser:
    name: str
    target_interest: str
    base_bid: float
    preferred_device: str
    min_age: int
    max_age: int

    def calculate_bid(self, user):
        bid = self.base_bid

        if user["interest"] == self.target_interest:
            bid *= 1.5

        if user["device"] == self.preferred_device:
            bid *= 1.2

        if self.min_age <= user["age"] <= self.max_age:
            bid *= 1.3

        if user["city"] == "Miami":
            bid *= 1.1

        return round(bid, 2)

    def calculate_click_probability(self, user):
        probability = 0.05

        # Interés correcto = mucha más probabilidad de clic
        if user["interest"] == self.target_interest:
            probability += 0.15

        # Dispositivo preferido
        if user["device"] == self.preferred_device:
            probability += 0.05

        # Edad dentro del público objetivo
        if self.min_age <= user["age"] <= self.max_age:
            probability += 0.08

        return min(probability, 0.90)


# ==========================================
# ANUNCIANTES
# ==========================================

advertisers = [
    Advertiser("Toyota", "cars", 2.50, "mobile", 25, 55),
    Advertiser("Tesla", "cars", 3.20, "desktop", 25, 50),
    Advertiser("Nike", "sports", 1.80, "mobile", 18, 35),
    Advertiser("Adidas", "sports", 2.10, "desktop", 18, 40),
    Advertiser("Starbucks", "coffee", 1.40, "mobile", 18, 45),
    Advertiser("Apple", "technology", 3.50, "mobile", 20, 45),
    Advertiser("Samsung", "technology", 3.00, "desktop", 20, 50),
]


# ==========================================
# POSIBLES CARACTERÍSTICAS DE USUARIOS
# ==========================================

interests = [
    "cars",
    "sports",
    "coffee",
    "technology"
]

cities = [
    "Miami",
    "Orlando",
    "Tampa",
    "New York",
    "Atlanta"
]

devices = [
    "mobile",
    "desktop"
]


# ==========================================
# GENERAR USUARIOS
# ==========================================

users = []

for user_id in range(1, 1001):

    users.append({
        "id": user_id,
        "age": random.randint(18, 65),
        "interest": random.choice(interests),
        "city": random.choice(cities),
        "device": random.choice(devices)
    })


# ==========================================
# EJECUTAR SUBASTAS
# ==========================================

results = []

for user in users:

    bids = []

    for advertiser in advertisers:

        if advertiser.target_interest == user["interest"]:

            bid = advertiser.calculate_bid(user)

            bids.append({
                "advertiser": advertiser,
                "bid": bid
            })

    if not bids:
        continue

    winner = max(
        bids,
        key=lambda item: item["bid"]
    )

    winning_advertiser = winner["advertiser"]

    # ======================================
    # SIMULAR CLIC
    # ======================================

    click_probability = (
        winning_advertiser
        .calculate_click_probability(user)
    )

    clicked = int(
        random.random() < click_probability
    )


    # ======================================
    # SIMULAR CONVERSIÓN
    # ======================================

    converted = 0

    if clicked:
        conversion_probability = 0.20

        converted = int(
            random.random() < conversion_probability
        )


    # ======================================
    # GUARDAR RESULTADO
    # ======================================

    results.append({
        "user_id": user["id"],
        "age": user["age"],
        "interest": user["interest"],
        "city": user["city"],
        "device": user["device"],
        "winner": winning_advertiser.name,
        "winning_bid": winner["bid"],
        "click_probability": round(
            click_probability,
            2
        ),
        "clicked": clicked,
        "converted": converted
    })


# ==========================================
# GUARDAR CSV
# ==========================================

with open(
    "auction_results.csv",
    "w",
    newline=""
) as file:

    fieldnames = [
        "user_id",
        "age",
        "interest",
        "city",
        "device",
        "winner",
        "winning_bid",
        "click_probability",
        "clicked",
        "converted"
    ]

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()
    writer.writerows(results)


# ==========================================
# RESUMEN
# ==========================================

total_clicks = sum(
    result["clicked"]
    for result in results
)

total_conversions = sum(
    result["converted"]
    for result in results
)

print("=== SIMULACIÓN COMPLETADA ===")
print(f"Subastas: {len(results)}")
print(f"Clics: {total_clicks}")
print(f"Conversiones: {total_conversions}")

if results:
    ctr = total_clicks / len(results) * 100

    print(f"CTR: {ctr:.2f}%")

print()
print("Datos guardados en auction_results.csv")
