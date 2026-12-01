"""Modelos de comparación para un objetivo numérico (demanda)."""
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


SEMILLA = 42


def comparar_regresores(X_train, X_test, y_train, y_test):
    """Compara una línea base con Ridge y RandomForest (variables numéricas).

    La partición debe realizarse **antes** de llamar a esta función, respetando
    la secuencia temporal si el objetivo es predecir ventas futuras.
    No incluir entre las entradas ninguna variable calculada usando el futuro.

    Devuelve: (tabla de métricas, diccionario de modelos entrenados).
    """
    modelos = {
        "Línea base (media)": DummyRegressor(strategy="mean"),
        "Regresión Ridge": make_pipeline(
            SimpleImputer(strategy="median"),
            StandardScaler(),
            Ridge(alpha=1.0),
        ),
        "Random Forest": make_pipeline(
            SimpleImputer(strategy="median"),
            RandomForestRegressor(n_estimators=150, random_state=SEMILLA, n_jobs=-1),
        ),
    }
    resultados = []
    for nombre, modelo in modelos.items():
        modelo.fit(X_train, y_train)
        pred = modelo.predict(X_test)
        resultados.append({
            "modelo": nombre,
            "MAE": mean_absolute_error(y_test, pred),
            "RMSE": mean_squared_error(y_test, pred) ** 0.5,
        })
    return pd.DataFrame(resultados).sort_values("MAE").reset_index(drop=True), modelos
