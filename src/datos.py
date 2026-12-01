"""Funciones reutilizables de carga e inspección de tablas de ventas."""
from pathlib import Path

import pandas as pd


def cargar_tabla(ruta: str | Path) -> pd.DataFrame:
    """Carga CSV o Excel sin alterar los registros del archivo de origen."""
    ruta = Path(ruta)
    if not ruta.is_file():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta}")
    if ruta.suffix.lower() == ".csv":
        return pd.read_csv(ruta)
    if ruta.suffix.lower() == ".xlsx":
        return pd.read_excel(ruta, engine="openpyxl")
    raise ValueError("Formato no admitido: usa un archivo .csv o .xlsx")


def resumen_calidad(df: pd.DataFrame) -> pd.DataFrame:
    """Entrega los tipos, faltantes y número de valores distintos por columna."""
    return pd.DataFrame({
        "tipo": df.dtypes.astype(str),
        "nulos": df.isna().sum(),
        "porcentaje_nulos": (df.isna().mean() * 100).round(2),
        "valores_distintos": df.nunique(dropna=True),
    })
