"""Funciones sencillas para la lectura y revisión de las ventas SmartStock."""
from pathlib import Path

import pandas as pd


def cargar_ventas(ruta_excel: str | Path) -> pd.DataFrame:
    """Lee la hoja original sin descartar ventas por el estado de pago.

    La fila 4 del Excel contiene los encabezados (header=3 en pandas).
    Las filas sin ID no representan transacciones en esta plantilla.
    """
    ruta_excel = Path(ruta_excel)
    if not ruta_excel.is_file():
        raise FileNotFoundError(
            f"No existe {ruta_excel}. Copia el Excel en datalake/raw/."
        )

    tabla = pd.read_excel(
        ruta_excel,
        sheet_name="VENTAS_POR_VALIDAR",
        header=3,
        engine="openpyxl",
    )
    columnas_requeridas = {
        "ID", "Producto original", "Categoría tentativa", "Fecha venta",
        "Precio registrado (COP)", "Costo registrado (COP)",
        "Estado de pago original",
    }
    faltantes = columnas_requeridas.difference(tabla.columns)
    if faltantes:
        raise ValueError(f"Faltan columnas necesarias: {sorted(faltantes)}")

    return tabla.loc[tabla["ID"].notna()].reset_index(drop=True).copy()


def resumen_calidad(tabla: pd.DataFrame) -> pd.DataFrame:
    """Resume tipos, cantidades y porcentajes de valores faltantes."""
    return pd.DataFrame({
        "tipo": tabla.dtypes.astype(str),
        "nulos": tabla.isna().sum(),
        "porcentaje_nulos": (100 * tabla.isna().mean()).round(1),
        "valores_distintos": tabla.nunique(dropna=True),
    })
