import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


# ==========================================
# 1. CARGAR LOS DATOS
# ==========================================

data = pd.read_csv("auction_results.csv")


# ==========================================
# 2. VARIABLES QUE USARÁ EL MODELO
# ==========================================

features = [
    "age",
    "interest",
    "city",
    "device",
    "winner",
    "winning_bid"
]

X = data[features]

# Variable que queremos predecir
y = data["clicked"]


# ==========================================
# 3. DISTRIBUCIÓN DE CLICS
# ==========================================

print("=== DISTRIBUCIÓN DE CLICS ===")
print(y.value_counts())

print()
print("Porcentajes:")
print(y.value_counts(normalize=True) * 100)

print()


# ==========================================
# 4. VARIABLES CATEGÓRICAS Y NUMÉRICAS
# ==========================================

categorical_features = [
    "interest",
    "city",
    "device",
    "winner"
]

numeric_features = [
    "age",
    "winning_bid"
]


# ==========================================
# 5. PREPARAR LOS DATOS
# ==========================================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categories",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        ),
        (
            "numbers",
            "passthrough",
            numeric_features
        )
    ]
)


# ==========================================
# 6. CREAR MODELO BALANCEADO
# ==========================================

model = Pipeline(
    steps=[
        (
            "preprocessor",
            preprocessor
        ),
        (
            "classifier",
            LogisticRegression(
                max_iter=1000,
                class_weight="balanced"
            )
        )
    ]
)


# ==========================================
# 7. DIVIDIR DATOS
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ==========================================
# 8. ENTRENAR
# ==========================================

model.fit(
    X_train,
    y_train
)


# ==========================================
# 9. HACER PREDICCIONES
# ==========================================

predictions = model.predict(
    X_test
)


# ==========================================
# 10. EVALUAR
# ==========================================

accuracy = accuracy_score(
    y_test,
    predictions
)


print("=== MODELO DE PREDICCIÓN DE CLICS ===")
print()

print(f"Datos totales: {len(data)}")
print(f"Datos de entrenamiento: {len(X_train)}")
print(f"Datos de prueba: {len(X_test)}")

print()

print(f"Accuracy: {accuracy:.2%}")

print()

print("=== REPORTE ===")

print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)