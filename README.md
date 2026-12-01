# Predicción de demanda para un emprendimiento de moda

**Diplomado de Análisis de Datos y Machine Learning en Python — Ruta Fundamentos**  
Facultad de Ciencias Exactas y Naturales, Universidad de Antioquia.

> Estado: estructura inicial del proyecto. Los datos, resultados y el modelo todavía no se han incorporado; este repositorio no representa una entrega terminada.

## 1. Problema y objetivo

Un pequeño emprendimiento comercializa calzado, bolsos, carteras y otros accesorios. Se busca estudiar sus registros históricos de ventas para identificar patrones y, si la cantidad y calidad de los datos lo permiten, **predecir la cantidad demandada por período y categoría** para apoyar decisiones de compra de inventario.

### Pregunta de investigación (provisional)

¿En qué medida las características de las ventas históricas (categoría, fecha y otras variables disponibles) permiten predecir la demanda futura mejor que una línea base sencilla?

### Hipótesis (provisional)

Los modelos que aprovechan características de las ventas históricas permitirán reducir el error de predicción frente a una línea base. Se contrastará con datos de prueba no utilizados en el entrenamiento. Esta hipótesis **no está demostrada**.

**Antes de fijar definitivamente la pregunta y el modelo** hay que revisar qué variables realmente contienen los archivos Excel, cuántas observaciones existen y si se pueden recuperar fechas de venta fiables. No se deben inventar fechas, cantidades ni resultados.

## 2. Requisitos de la Ruta Fundamentos

Según `Directrices_Trabajo_Final_Ruta_Fundamentos.pdf` del curso:

- Repositorio público, organizado, con este README y dependencias.
- Datos originales en `datalake/raw/` sin editar (publicar únicamente datos sin información personal o comercial sensible); limpieza programática y datos procesados en `datalake/processed/`.
- Al menos un módulo propio en `src/` importado desde notebooks.
- EDA con gráficas explicadas.
- Una línea base y, al menos, dos modelos más, comparados con una métrica apropiada en datos de prueba.
- Modelo final en `models/` (por ejemplo `.joblib`) y predicción con un dato nuevo.
- Artículo PDF de máximo cuatro páginas, incluido en `reports/`, con resultados consistentes con los notebooks.
- Notebooks ejecutables de principio a fin con semillas fijas.

**Fecha de entrega indicada por las directrices: 5 de diciembre de 2026.**

No se exige Docker, FastAPI, PostgreSQL ni Streamlit.

## 3. Organización

```text
prediccion-demanda-moda/
├── README.md
├── requirements.txt
├── .gitignore
├── .vscode/
│   └── extensions.json
├── datalake/
│   ├── raw/                 # datos originales aptos para compartir
│   └── processed/           # resultados de la limpieza
├── src/
│   ├── datos.py             # lectura y revisión inicial de datos
│   └── modelo.py            # comparación de modelos de regresión
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_preparacion.ipynb
│   ├── 03_entrenamiento.ipynb
│   └── 04_evaluacion.ipynb
├── models/
└── reports/
    ├── figuras/
    └── GUIA_ARTICULO.md
```

Los notebooks son **plantillas iniciales**, no un análisis completo: se ajustarán una vez se verifiquen los Excel y las fechas históricas.

## 4. Crear el entorno en VS Code (Windows / PowerShell)

Abrir esta carpeta en VS Code y abrir **Terminal > New Terminal**.

**Opción recomendada por el curso: `uv`**

```powershell
uv --version
uv venv --python 3.11
uv pip install --python .venv\Scripts\python.exe -r requirements.txt
```

Si `uv` no está instalado, consultar https://docs.astral.sh/uv/getting-started/installation/ .

Como alternativa, si Python 3.11 ya está instalado:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Después, en VS Code, seleccionar `Python: Select Interpreter` y el intérprete `.venv`. En cada notebook, usar el mismo kernel.

La carpeta `.venv/` nunca se sube al repositorio.

## 5. Orden de trabajo

1. `01_eda.ipynb`: inspeccionar columnas, calidad de registros, valores faltantes y gráficas.
2. `02_preparacion.ipynb`: normalizar columnas, unificar fuentes, definir período, variable objetivo y partición temporal; guardar datos procesados.
3. `03_entrenamiento.ipynb`: línea base más **al menos dos modelos**, entrenar sobre datos históricos y registrar resultados.
4. `04_evaluacion.ipynb`: comparar métricas sobre datos de prueba, interpretar errores, guardar modelo final y probar una predicción nueva.
5. Escribir el artículo (`reports/articulo.pdf`), incorporando tabla de métricas, figura, conclusiones, limitaciones y referencias.

### Protección de los datos

No publicar nombres, teléfonos, direcciones, números de cliente, chats de WhatsApp, precios de compra confidenciales ni hojas de cálculo personales. Crear, si corresponde, un **archivo exportado anonimizado** para el repositorio y documentar claramente ese proceso; conservar las fuentes privadas originales fuera de GitHub.

Esta plantilla ignora Excel (`.xlsx`, `.xls`) para reducir el riesgo de divulgación accidental, pero **debe revisarse manualmente `git status` antes de cada commit**. Un archivo CSV también puede contener datos personales.

## 6. Reproducibilidad

Utilizar `random_state=42` al entrenar modelos aleatorios. Si se predicen ventas futuras, separar entrenamiento y prueba respetando el tiempo (evitar mezclar datos futuros en entrenamiento o en la construcción de variables). Al cerrar el proyecto, congelar dependencias si se requiere:

```powershell
uv pip freeze --python .venv\Scripts\python.exe > requirements-lock.txt
```

## 7. Fuente de datos

Registros de ventas propios del emprendimiento (sujetos a revisión, autorización y anonimización). **Pendiente:** documentar períodos, significado de columnas, procedencia de cada archivo y limitaciones de cobertura.
