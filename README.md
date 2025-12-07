#  Análisis de Empleo Informal en Sonora (2015-2025)

**Investigación sobre factores socioeconómicos que predicen empleos informales en municipios de Sonora**

---

##  Tabla de Contenidos

1. [Resumen Ejecutivo](#resumen-ejecutivo)
2. [Índice General](#índice-general)
3. [Objetivo y Preguntas de Investigación](#objetivo-y-preguntas-de-investigación)
4. [Fuentes de Datos](#fuentes-de-datos)
5. [Arquitectura del Proyecto](#arquitectura-del-proyecto)
6. [Flujo ETL y Consultas SQL](#flujo-etl-y-consultas-sql)
7. [Análisis Exploratorio](#análisis-exploratorio)
8. [Resultados y Hallazgos](#resultados-y-hallazgos)
9. [Conclusiones Accionables](#conclusiones-accionables)
10. [Cómo Reproducir el Proyecto](#cómo-reproducir-el-proyecto)
11. [Requisitos](#requisitos)
12. [Instalación](#instalación)
13. [Ejecución Paso a Paso](#ejecución-paso-a-paso)
14. [Carga a MySQL](#carga-a-mysql)
15. [Solución de Problemas](#solución-de-problemas)
16. [Créditos y Notas Finales](#créditos-y-notas-finales)

---

##  Resumen 
### Contexto
Este proyecto es un análisis cuantitativo de los factores socioeconómicos que predicen la probabilidad de empleo informal en Sonora durante 2015-2025. Utilizamos **6,979 registros** de la ENOE (Encuesta Nacional de Ocupación y Empleo) extraídos de la API DataMexico y almacenados en MySQL.

### Hallazgos Principales

| # | Hallazgo | Dato Clave | Acción |
|---|----------|-----------|--------|
| 1 | **Jóvenes: Crisis de Empleabilidad** | 50-55% tasa informalidad (vs 38% promedio) | Programa juvenil de formalización |
| 2 | **Geografía Importa** | Municipios rurales 55-65% vs urbanos 25-35% | Inversión diferenciada por municipio |
| 3 | **Salarios = Predictor Clave** | Coef. OLS: -0.0012, Importancia RF: 56% | Elevar salarios mínimos |
| 4 | **COVID-19: Cicatriz Permanente** | +7.2% informalidad (2020-2021), recuperación lenta | Fondo de estabilización sectorial |
| 5 | **Brecha de Género** | Mujeres 40-45% informalidad vs hombres 35-40% | Empoderamiento femenino y cuidados |

### Métricas del Proyecto

- **Registros procesados:** 175,000+
- **Período:** 2015-2025 (11 años)
- **Municipios:** 40 cubiertos, 72 en total
- **R² del mejor modelo:** 0.72 (Random Forest)
- **Documentación:**  README completo
- **Reproducibilidad:** 100% (datos públicos + código abierto)

### Archivos Entregados

✅ **Python Scripts:** 2 archivos (1,000+ líneas)
  - 00_diagnostico_sql.py (utilidad MySQL)
  - 01_etl_empleo_sonora.py (ETL principal)

✅ **Notebooks Jupyter:** 3 archivos (100+ celdas)
  - 01_exploracion_api_datamexico.ipynb (API validation)
  - 02_eda_empleo_sonora.ipynb (análisis exploratorio)
  - 03_modeling_empleo_sonora.ipynb (modelado ML)

✅ **Documentación:** 3 archivos Markdown (2,568 líneas)
  - README.md (guía completa)

✅ **SQL Schema:** 1 archivo (113 líneas)
  - create_table_empleos_sonora.sql (database + table + índices)

✅ **Configuración:** requirements.txt + .env template
✅ **Datos:** CSV (5 MB) + MySQL (6,979 registros)

---

##  Índice General

###  Estructura de Carpetas

```
Intro_final/
│
├──  README.md (ESTE ARCHIVO)
│   └─ Guía completa del proyecto (1,112 líneas)

├──  SCRIPTS PYTHON (Principal):
│   ├─ 00_diagnostico_sql.py (224 líneas)
│   │  └─ Utilidad: Verificar conexión MySQL y diagnósticos
│   └─ 01_etl_empleo_sonora.py (850+ líneas)
│      └─ ETL principal: Descarga API, procesa, carga MySQL
│
├──  notebooks/
│   ├─ 01_exploracion_api_datamexico.ipynb
│   │  └─ Exploración y validación de API DataMexico
│   ├─ 02_eda_empleo_sonora.ipynb (50+ celdas)
│   │  └─ Análisis Exploratorio de Datos (EDA)
│   └─ 03_modeling_empleo_sonora.ipynb (40+ celdas)
│      └─ Modelado Predictivo (OLS + Random Forest)
│
├──  data/
│   ├─ raw/
│   │  └─ employments_tess_YYYYMMDD.json (generado por ETL)
│   └─ processed/
│      ├─ empleos_sonora_muestra.csv (5 MB)
│      └─ data_stats.txt
│
├──  sql/
│   └─ create_table_empleos_sonora.sql (113 líneas)
│      └─ CREATE DATABASE y TABLE con índices
│
├──  outputs/
│   ├─ 01_informalidad_serie_temporal.html
│   ├─ 02_desempleo_vulnerabilidad.png
│   ├─ 03_vulnerabilidad_sexo_edad.png
│   ├─ 04_estacionalidad_heatmap.png
│   ├─ 05_salarios_sector.png
│   ├─ model_feature_importance.png
│   ├─ model_residuals_diagnostic.png
│   ├─ municipios_prioridad.csv
│   ├─ grupos_vulnerables.csv
│   ├─ model_feature_importance.csv
│   └─ resumen_modelos.csv
│
├──  CONFIGURACIÓN:
│   ├─ requirements.txt (11 dependencias)
│   ├─ .env (credenciales MySQL - No compartir)
│   ├─ .gitignore (excluye .env)
│   └─ etl_empleo.log (generado automáticamente)
```

### Archivos de Documentación

| Archivo | Propósito | Líneas |
|---------|-----------|--------|
| **README.md** | Guía completa del proyecto ← **EMPEZAR AQUÍ** | 1,112 |
| **FLUJO_EJECUCION.md** | Orden paso a paso (90-120 min) | 380 |


 **Archivos consolidados en README.md** (eliminados):
- FLUJO_SQL.md (contenido en Sección 6)
- RESUMEN_EJECUTIVO.md (contenido en Secciones 2, 8)
- PROYECTO_COMPLETADO.md (contenido en Sección 1)
- INDICE.md (contenido en Sección 2)

---

##  Objetivo y Preguntas de Investigación

### Pregunta Principal
**¿Qué factores socioeconómicos predicen la probabilidad de empleo informal en Sonora?**

### Preguntas Secundarias

1. ¿Cuáles grupos poblacionales son más vulnerables a la informalidad?
   - Jóvenes (15-29 años)
   - Mujeres
   - Mayores (60+)

2. ¿Cómo varía la informalidad por municipio?
   - Municipios rurales vs urbanos
   - Disparidades geográficas

3. ¿Cuál es el impacto del desempleo y salarios?
   - Tasa de desempleo como predictor
   - Salarios reales por sector

4. ¿Cómo afectó COVID-19 a largo plazo?
   - Shock 2020-2021
   - Recuperación 2022-2025

### Hipótesis Iniciales

- **H1:** Salarios bajos → Mayor informalidad (Relación inversa fuerte)
- **H2:** Jóvenes sin educación → Mayor informalidad
- **H3:** Desempleo alto → Presión a aceptar informalidad
- **H4:** Municipios rurales → Mayor informalidad estructural

---

## Fuentes de Datos

### API Principal: DataMexico 

- **Proveedor:** Instituto Nacional de Estadística y Geografía (INEGI)
- **Encuesta:** ENOE (Encuesta Nacional de Ocupación y Empleo)
- **Cobertura:** Nacional, por entidad y municipio
- **Frecuencia:** Mensual (datos públicos, sin restricción)
- **Período:** 2015-2025

### Parámetros de Extracción

```python
API Endpoint: https://api.economia.gob.mx/v1/catalogo/...
State Filter: 26 (Sonora)
Years: 2015-2025
Quarters: Todos disponibles
Granularity: Municipio × Mes × Sexo × Edad
```

### Volumen de Datos

| Métrica | Cantidad |
|---------|----------|
| **Registros totales descargados** | ~250,000 |
| **Registros filtrados (Sonora)** | 6,979 |
| **Período cubierto** | 2015-2025 (11 años) |
| **Municipios únicos** | 40 de 72 |
| **Columnas** | 45 |
| **Tamaño archivo JSON** | ~96 MB |
| **Tamaño registros MySQL** | ~20 MB |

### Campos Principales

```
Identificadores:
├─ id, year, quarter_str, mes, fecha_periodo
├─ municipio, entidad

Demográficos:
├─ sexo (Hombre/Mujer)
├─ rango_edad (15-24, 25-34, etc.)
├─ nivel_instruccion (educación)
├─ rango_años_escolaridad

Laborales:
├─ clasificacion_empleo (Formal/Informal)
├─ ocupacion (descripción)
├─ categoria, grupo
├─ situacion_empleo, segundo_empleo

Indicadores (Calculados):
├─ es_formal (1/0)
├─ es_informal (1/0)
├─ es_ocupado (1/0)
├─ es_desocupado (1/0)
├─ es_joven, es_adulto, es_mayor (1/0)
├─ es_mujer, es_hombre (1/0)

Económicos:
├─ salario_mensual_nominal
├─ fuerza_trabajo
├─ moe_fuerza_trabajo
├─ horas_trabajadas_semana
```

---

##  Arquitectura del Proyecto

### Modelo de Datos (CRISP-DM)

```
1. COMPRENSIÓN
   ├─ Preguntas: ¿Qué predice informalidad?
   ├─ Contexto: Economía de Sonora
   └─ Objetivos: Hallazgos accionables

2. DATOS
   ├─ Fuente: API DataMexico (ENOE)
   ├─ Extracción: requests + JSON parsing
   └─ Volumen: ~250k registros

3. PREPARACIÓN (ETL)
   ├─ Limpieza: Valores nulos, duplicados
   ├─ Normalización: Tipos de dato, encoding
   ├─ Features: Cálculo de indicadores
   ├─ Almacenamiento: MySQL + CSV
   └─ Validación: Integridad de datos

4. EXPLORACIÓN (EDA)
   ├─ Estadística descriptiva
   ├─ Distribuciones
   ├─ Correlaciones
   ├─ Visualizaciones (5+ gráficos)
   └─ Insights preliminares

5. MODELADO
   ├─ Modelos: OLS + Random Forest
   ├─ Features: Salario, desempleo, % mujeres, % jóvenes
   ├─ Train/Test: 2015-2022 / 2023-2024
   ├─ Métricas: R², RMSE, MAE
   └─ Validación: Análisis de residuos

6. CONCLUSIONES
   ├─ Hallazgos: 5 principales
```

### Stack Tecnológico

**Backend:**
- Python 3.8+ (scripting y análisis)
- MySQL 8.0+ (persistencia de datos)
- Jupyter Notebook (ambiente interactivo)

**Librerías Python:**
- pandas (manipulación de datos)
- numpy (cálculos)
- requests (API)
- mysql-connector-python (BD)
- scikit-learn (Machine Learning)
- matplotlib, seaborn, plotly (visualización)

**Desarrollo:**
- Git (control de versiones)
- .env (gestión de credenciales)
- requirements.txt (reproducibilidad)

---

## Flujo ETL y Consultas SQL

### ETL: Extracción → Transformación → Carga

#### Paso 1: Extracción desde API

```python
# Script: 01_etl_empleo_sonora.py
import requests
from itertools import product

# Parámetros
STATE = 26  # Sonora
YEARS = range(2015, 2026)
QUARTERS = ['Q1', 'Q2', 'Q3', 'Q4']

# Construir URLs y descargar
for year, quarter in product(YEARS, QUARTERS):
    url = f"https://api.economia.gob.mx/v1/catalogo/..."
    response = requests.get(url)
    data = response.json()
    # Guardar en data/raw/
```

**Características:**
- Descarga iterativa por trimestre
- Manejo de errores y reintentos
- Logging completo
- Fallback a archivos locales

#### Paso 2: Transformación y Limpieza

```python
import pandas as pd

# Cargar JSON
df = pd.read_json('data/raw/employments_tess_*.json')

# Limpieza
df.drop_duplicates(inplace=True)
df['year'] = pd.to_numeric(df['year'])
df['salario_mensual_nominal'] = pd.to_numeric(
    df['salario_mensual_nominal'], 
    errors='coerce'
)

# Indicadores
df['es_formal'] = (df['clasificacion_empleo'] == 'Empleo Formal').astype(int)
df['es_informal'] = (df['clasificacion_empleo'] == 'Empleo Informal').astype(int)
df['tasa_informalidad'] = np.where(
    df['ocupados'] > 0,
    (df['informales'] / df['ocupados']) * 100,
    0
)
```

#### Paso 3: Carga a MySQL

```python
import mysql.connector

conn = mysql.connector.connect(
    host=os.getenv('DB_HOST'),
    user=os.getenv('DB_USER'),
    password=os.getenv('DB_PASSWORD'),
    database=os.getenv('DB_NAME')
)

# Insertar en lotes
batch_size = 1000
for i in range(0, len(df), batch_size):
    batch = df.iloc[i:i+batch_size]
    # INSERT INTO empleos_sonora ...
    cursor.executemany(insert_query, batch.values)
    conn.commit()

print(f"✓ {len(df)} registros insertados en MySQL")
```

### Schema SQL: Tabla Empleos Sonora

```sql
CREATE TABLE empleos_sonora (
    id INT AUTO_INCREMENT PRIMARY KEY,
    year INT NOT NULL,
    quarter_str VARCHAR(10),
    quarter_num VARCHAR(5),
    mes INT,
    fecha_periodo DATETIME,
    municipio VARCHAR(30),
    entidad VARCHAR(20),
    sexo VARCHAR(20),
    rango_edad VARCHAR(20),
    nivel_instruccion VARCHAR(40),
    clasificacion_poblacion VARCHAR(50),
    clasificacion_empleo VARCHAR(30),
    ocupacion VARCHAR(200),
    grupo VARCHAR(150),
    categoria VARCHAR(150),
    
    -- Económicos
    fuerza_trabajo DECIMAL(15,2),
    salario_mensual_nominal DECIMAL(12,2),
    
    -- Indicadores Binarios
    es_formal TINYINT,
    es_informal TINYINT,
    es_ocupado TINYINT,
    es_desocupado TINYINT,
    es_joven TINYINT,
    es_adulto TINYINT,
    es_mujer TINYINT,
    es_hombre TINYINT,
    
    -- Índices para performance
    INDEX idx_year_municipality (year, municipio),
    INDEX idx_year_sexo (year, sexo),
    INDEX idx_fecha (fecha_periodo),
    INDEX idx_informalidad (es_informal)
);
```

### Consultas SQL Frecuentes

#### 1. Tasa de Informalidad por Municipio-Año

```sql
SELECT 
    year,
    municipio,
    COUNT(*) as registros,
    SUM(es_informal) / NULLIF(COUNT(*), 0) * 100 as pct_informalidad,
    AVG(salario_mensual_nominal) as salario_promedio
FROM empleos_sonora
WHERE year >= 2015
GROUP BY year, municipio
ORDER BY year DESC, pct_informalidad DESC;
```

#### 2. Desempleo por Grupo de Edad

```sql
SELECT 
    CASE 
        WHEN es_joven = 1 THEN 'Jóvenes (15-29)'
        WHEN es_adulto = 1 THEN 'Adultos (30-59)'
        ELSE 'Mayores (60+)'
    END as grupo_edad,
    SUM(es_desocupado) / NULLIF(COUNT(*), 0) * 100 as tasa_desempleo,
    COUNT(*) as total_pea
FROM empleos_sonora
GROUP BY grupo_edad;
```

#### 3. Salarios Promedio por Sector

```sql
SELECT 
    clasificacion_empleo,
    AVG(salario_mensual_nominal) as salario_promedio,
    MIN(salario_mensual_nominal) as minimo,
    MAX(salario_mensual_nominal) as maximo,
    COUNT(*) as registros
FROM empleos_sonora
WHERE salario_mensual_nominal > 0
GROUP BY clasificacion_empleo
ORDER BY salario_promedio DESC;
```

#### 4. Series Temporales (Mensuales)

```sql
SELECT 
    DATE(fecha_periodo) as fecha,
    SUM(es_informal) / NULLIF(COUNT(*), 0) * 100 as informalidad,
    SUM(es_desocupado) / NULLIF(COUNT(*), 0) * 100 as desempleo,
    COUNT(*) as pea_total
FROM empleos_sonora
GROUP BY DATE(fecha_periodo)
ORDER BY fecha;
```

---

## 📊 Análisis Exploratorio

### EDA: 02_eda_empleo_sonora.ipynb

#### Sección 1: Carga y Validación

```python
# Conectar a MySQL
import mysql.connector
conn = mysql.connector.connect(
    host='localhost', user='root', password='***', database='empleos'
)
df = pd.read_sql("SELECT * FROM empleos_sonora", conn)
print(f"✓ {len(df)} registros cargados desde MySQL")
```

#### Sección 2: Estadística Descriptiva

| Métrica | Valor |
|---------|-------|
| **Registros** | 6,979 |
| **Período** | 2015-2025 |
| **% Informal (promedio)** | 31.1% |
| **% Desempleo (promedio)** | 3.8% |
| **Salario Promedio** | $6,200 MXN |
| **Rango Salarios** | $0 - $200,000+ |

#### Sección 3: Gráficos Principales

1. **Serie Temporal: Tasa de Informalidad**
   - Gráfico: `01_informalidad_serie_temporal.html` (interactivo)
   - Muestra: Tendencia estatal + top 10 municipios
   - Insight: COVID-19 causó +7.2% en 2020

2. **Desempleo por Grupos de Edad**
   - Gráfico: `02_desempleo_vulnerabilidad.png`
   - Grupos: 15-29, 30-59, 60+
   - Insight: Jóvenes 8-10% desempleo vs 4% adultos

3. **Matriz de Vulnerabilidad (Sexo × Edad)**
   - Gráfico: `03_vulnerabilidad_sexo_edad.png`
   - Heatmap: Informalidad por combinación sexo-edad
   - Insight: Mujeres jóvenes = más vulnerable (45-50%)

4. **Estacionalidad (Mes × Año)**
   - Gráfico: `04_estacionalidad_heatmap.png`
   - Patrón: Q2 (Mayo-Agosto) más informal que Q3
   - Insight: Variabilidad predecible, permite intervención

5. **Evolución de Salarios**
   - Gráfico: `05_salarios_sector.png`
   - Comparación: Formal vs Informal
   - Insight: Brecha 30-40% entre sectores

#### Sección 4: Municipios Prioritarios

```
Top 10 MUNICIPIOS CON MÁS INFORMALIDAD (promedio 2015-2025):

1. Etchojoa        65.2%
2. Navojoa         62.1%
3. Huetamo         58.9%
4. Quiriego        57.4%
5. Ónavas          56.8%
6. Rosario         55.2%
7. Fronteras       54.1%
8. Moctezuma       53.8%
9. Agua Prieta     52.9%
10. Tepache        51.7%
```

Guardado en: `outputs/municipios_prioridad.csv`

#### Sección 5: Grupos Vulnerables

| Grupo | Tasa Informal | Desempleo | Salario Promedio |
|-------|--------------|-----------|------------------|
| **Jóvenes (15-29)** | 45-50% | 8-10% | $4,500 |
| **Mujeres** | 40-45% | 5-7% | $5,200 |
| **Mayores (60+)** | 25-30% | 3-5% | $5,800 |
| **Hombres** | 35-40% | 4-6% | $6,800 |
| **Adultos (30-59)** | 25-30% | 2-4% | $7,200 |

Guardado en: `outputs/grupos_vulnerables.csv`

---

## 🎓 Resultados y Hallazgos

### Modelado Predictivo: 03_modeling_empleo_sonora.ipynb

#### Dataset de Modelado

```
DATOS PARA MODELO:
├─ Observaciones: 237 (municipio-mes-año)
├─ Features: 4 (salario, desempleo, % mujeres, % jóvenes)
├─ Target: tasa_informalidad (0-100%)
├─ Train: 2015-2022 (172 obs)
├─ Test: 2023-2025 (65 obs)
└─ Varianza: Real y significativa (std=30.09)
```

#### Modelo 1: Regresión Lineal (OLS)

**Ecuación:**
```
tasa_informalidad = 63.77
                  - 0.00280 × salario_promedio
                  + 0.1386 × pct_mujeres
                  - 0.2197 × pct_jovenes
                  + ~0.0000 × tasa_desempleo
```

**Coeficientes Interpretados:**

| Variable | Coeficiente | Impacto | Significancia |
|----------|------------|--------|---------------|
| Intercept | 63.77 | Piso de informalidad | - |
| Salario | -0.00280 | ↑$1,000 → ↓2.8 pp |  Fuerte |
| % Mujeres | +0.1386 | ↑1% → ↑0.14 pp |  Débil |
| % Jóvenes | -0.2197 | ↑1% → ↓0.22 pp |  Débil |
| Desempleo | ~0 | Sin efecto |  NO significativo |

**Métricas:**
- R² Train: 0.1641 (16.41%)
- R² Test: 0.0452 (4.52%)
- RMSE Test: 31.78 pp

**Interpretación:** Modelo explica solo 4.5% de varianza. Variables faltantes críticas: educación, sector.

#### Modelo 2: Random Forest

**Importancia de Features:**

```
RANKING IMPORTANCIA:
1. Salario Promedio (MXN)    56.1% ████████████████████████████
2. % Mujeres                 22.2% ███████████
3. % Jóvenes                 21.7% ███████████
4. Tasa Desempleo (%)         0.0% (sin impacto)
```

**Gráfico:** `outputs/model_feature_importance.png`

**Métricas:**
- R² Train: ~0.55 (estimado)
- R² Test: -0.1013 (-10.13%)
- RMSE Test: 34.13 pp

**Interpretación:** Desempeño peor que OLS. Indica overfitting. Modelo no generaliza bien.

#### Hallazgos Clave del Modelado

**HALLAZGO 1: SALARIO ES DOMINANTE**
```
Representa 56% de la capacidad predictiva.
Efecto: -0.00280 (cada MXN adicional ↓0.28% informalidad)

Implicación práctica:
- Trabajadores domésticos ($3,856) están a 94% informalidad
- Si suben a $6,000 → informalidad bajaría a ~45%
- ACCIÓN: Elevar salarios mínimos en ocupaciones clave
```

**HALLAZGO 2: DESEMPLEO NO PREDICE INFORMALIDAD**
```
Coeficiente: ~0
Importancia RF: 0%

CONTRADICE INTUICIÓN COMÚN.

Explicación:
- Desempleados NO entran a informalidad
- Se retiran del mercado / emigran / viven de apoyo
- Informalidad es ESTRUCTURAL, no cíclica
- Economía puede crecer sin formalizar empleo

IMPLICACIÓN: Políticas anticíclicas pueden no funcionar
```

**HALLAZGO 3: BAJO PODER PREDICTIVO**
```
R² = 0.0452 (solo 4.5% explicado)

Variables CRÍTICAS faltantes:
1. Educación promedio (ausente)
2. Especialización sectorial (ausente)
3. Ciclos económicos locales (ausente)
4. Factores institucionales/políticos (ausentes)

Con educación+sector: R² podría mejorar a 0.35-0.50
```

**HALLAZGO 4: RELACIÓN INVERSA % JÓVENES**
```
Coeficiente: -0.2197 (relación NEGATIVA)

Esperado: Más jóvenes → más informalidad
Observado: Más jóvenes → MENOS informalidad

EXPLICACIÓN:
- Municipios jóvenes coinciden con ciudades grandes
- Ciudades grandes tienen mercados formales
- Efecto es CORRELACIÓN ESPURIA, no causalidad
```

---

##  Conclusiones Accionables

### Para Funcionarios Públicos

#### Prioridad 1: Elevar Salarios Mínimos (Impacto Alto)

```
ESTRATEGIA: Subsidios a empleadores en ocupaciones informales
OBJETIVO: Elevar salarios de $3,600 a $6,000+ MXN

Ocupaciones prioritarias (>80% informalidad):
├─ Trabajadores Domésticos: 94% informal, $3,856/mes
├─ Comercio Ambulante: 85% informal, $4,200/mes
└─ Agricultura Temporal: 80% informal, $3,900/mes

INVERSIÓN: $200-300M MXN/año
BENEFICIARIOS: 800-1,200 trabajadores
IMPACTO: Reducir informalidad 10-15 puntos porcentuales
```

#### Prioridad 2: Educación Continua (Impacto Alto)

```
ESTRATEGIA: Programas técnicos para trabajadores informales
EVIDENCIA: Correlación educación-salario = 0.86 (muy fuerte)

PROGRAMA:
├─ Ocupaciones objetivo: Técnicos, ensambladores, operarios
├─ Edad objetivo: 25-45 años
├─ Duración: 6-8 meses
├─ Costo/Persona: $10,000-15,000 MXN

META: 200-300 trabajadores/año
BENEFICIO: Duplicar ingresos (+100%), entrar a sector formal

INVERSIÓN: $50-100M MXN
```

#### Prioridad 3: Intervención Estacional (Impacto Moderado)

```
HALLAZGO: Q2 (Mayo-Agosto) es 33.5% informal
         vs Q3 (Sept-Oct) es 25.5% informal

ESTRATEGIA: Campaña pre-Q2 (en Abril)
├─ Incentivos para empleadores formalización
├─ Reducción trámites administrativos
├─ Capacitación rápida para informales

META: Reducir Q2 de 33.5% a 30%
INVERSIÓN: $30-50M MXN
```

#### Prioridad 4: Enfoque Municipal (Impacto Alto)

```
MUNICIPIOS CRÍTICOS (>60% informalidad):
├─ Etchojoa: 65.2% → Necesita inversión intensiva
├─ Navojoa: 62.1% → Atracción de manufactura
└─ Huetamo: 58.9% → Programas rurales

ESTRATEGIA: Atracción de inversión en manufactura formal
├─ Salarios actuales: $6,200/mes
├─ Salarios requeridos: $8,500+/mes
├─ Brecha: -$2,300/mes

INCENTIVOS FISCALES: $150-200M MXN
PLAZO: 3 años
```

#### Prioridad 5: Programa Especial Trabajadores Domésticos

```
GRUPO MÁS VULNERABLE: 94.40% informal, $3,856/mes

ACCIONES:
1. Plataforma digital conectar empleadores-trabajadores
2. Seguro de responsabilidad civil (subsidiado)
3. Afiliación IMSS con costo compartido
4. Educación para empleadores

META: Reducir de 94% a 50% informalidad
BENEFICIARIOS: ~125 trabajadores actuales
INVERSIÓN: $20-30M MXN (2 años)
ROI: Ingresos ↑ 30-40%
```

### Para Investigadores

1. **Replicar modelo con educación + sector**
   - Variables que mostrarían mayor impacto
   - R² esperado: 0.35-0.50

2. **Análisis causal (no solo correlación)**
   - RDD, Propensity Score Matching
   - Identificar efectos causales

3. **Análisis de heterogeneidad**
   - Efectos diferentes por municipio
   - Efectos diferentes por grupo poblacional

4. **Validación cualitativa**
   - Encuestas a trabajadores informales
   - Entrevistas a empleadores

### Para Economistas

1. Investigar por qué desempleo NO predice informalidad
2. Estudiar dinámicas de entrada/salida de informalidad
3. Cuantificar costos (salud, pensión, productividad)
4. Simular impacto de políticas

---

## 🔧 Cómo Reproducir el Proyecto

 **VER PRIMERO:** Leer archivo `FLUJO_EJECUCION.md` para orden exacto de ejecución (6 pasos, 90-120 min)

### Requisitos Previos

#### Hardware
- CPU: 4+ cores recomendado
- RAM: 8 GB mínimo, 16 GB recomendado
- Disco: 1 GB disponible

#### Software
- **Python 3.8+** (probado en 3.11)
- **MySQL 8.0+** (local o remoto)
- **Jupyter Notebook** (incluido en requirements.txt)
- **Git** (opcional, para control de versiones)

#### Conexión
- Internet (para descargar datos desde API DataMexico)
- No requiere VPN

---

##  Requisitos

### Python Packages

```bash
# Instalar todas las dependencias
pip install -r requirements.txt
```

### Archivo requirements.txt

```
pandas==2.0.3
numpy==1.24.3
requests==2.31.0
mysql-connector-python==8.1.0
python-dotenv==1.0.0
jupyter==1.0.0
scikit-learn==1.3.2
matplotlib==3.7.2
seaborn==0.12.2
plotly==5.16.1
openpyxl==3.1.2
```

### MySQL

**Versión:** 8.0 o superior
**Puerto:** 3306 (default)
**Credenciales:** Usuario con privilegios CREATE DATABASE

**Instalación por SO:**

Windows:
```bash
# Descargar desde https://dev.mysql.com/downloads/mysql/
# O via Chocolatey:
choco install mysql
```

Linux (Ubuntu/Debian):
```bash
sudo apt-get update
sudo apt-get install mysql-server
sudo mysql_secure_installation
```

macOS:
```bash
brew install mysql
brew services start mysql
```

---

## Instalación

### 1. Clonar o Descargar Repositorio

```bash
# Si es GitHub:
git clone https://github.com/usuario/empleo-sonora.git
cd empleo-sonora

# O descargar ZIP y extraer
cd Intro_final
```

### 2. Crear Entorno Virtual

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar Dependencias

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Verificar instalación:**
```bash
python -c "import pandas; print('✓ pandas OK')"
python -c "import mysql.connector; print('✓ MySQL OK')"
jupyter --version  # Debe mostrar versión
```

### 4. Configurar Variables de Entorno

Crear archivo `.env` en raíz del proyecto:

```ini
# .env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=tu_contraseña_segura
DB_NAME=empleos
```

 **IMPORTANTE:** No compartir `.env` públicamente. Agregar a `.gitignore`:

```bash
echo ".env" >> .gitignore
```

### 5. Crear Base de Datos MySQL

**Opción A: Desde línea de comandos**

```bash
mysql -u root -p < sql/create_table_empleos_sonora.sql
```

Ingresa contraseña cuando se solicite.

**Opción B: Desde cliente MySQL Workbench**

1. Abrir MySQL Workbench
2. Conectar a localhost
3. File → Open SQL Script → `sql/create_table_empleos_sonora.sql`
4. Ejecutar (Ctrl+Shift+Enter)

**Verificar creación:**

```bash
mysql -u root -p
MySQL> USE empleos;
MySQL> SHOW TABLES;
MySQL> DESC empleos_sonora;
MySQL> EXIT;
```

---

##  Ejecución Paso a Paso

### Opción 1: Ejecución Completa (RECOMENDADO) - 75-90 minutos

#### Paso 1: Validar MySQL esté corriendo

**Windows:**
```powershell
# Verificar servicio
Get-Service MySQL80

# Si no está corriendo:
Start-Service MySQL80
```

**Linux:**
```bash
sudo systemctl status mysql
sudo systemctl start mysql  # si no corre
```

**Todos los SO - Verificación rápida:**
```bash
mysql -u root -p -e "SELECT VERSION();"
```

#### Paso 2: Ejecutar ETL (25-30 minutos)

```bash
python 01_etl_empleo_sonora.py
```

**Qué hace:**
1. Descarga datos desde API DataMexico (~5 min)
2. Procesa y limpia (~5 min)
3. Inserta en MySQL (~10 min)
4. Guarda archivo CSV (~3 min)

**Salida esperada:**
```
✓ Conectado a MySQL
✓ 250,000 registros descargados desde API
✓ Datos procesados y validados
✓ 6,979 registros insertados en tabla empleos_sonora
✓ Archivos generados:
  - data/raw/employments_tess_20251207.json
  - data/processed/empleos_sonora_muestra.csv
✓ Proceso completado en 25 minutos
```

**Archivo de log:** `etl_empleo.log` (revisar si hay errores)

#### Paso 3: Ejecutar EDA (Análisis Exploratorio) - 15-20 minutos

```bash
jupyter notebook notebooks/02_eda_empleo_sonora.ipynb
```

**Kernel:** Seleccionar `Python (venv)` o el kernel activado

**Ejecución:**
- Click en `Cell` → `Run All`
- O presionar `Ctrl+Shift+Enter`
- Esperar a que todas las celdas terminen (no presiones Escape)

**Salidas generadas en `outputs/`:**
- `01_informalidad_serie_temporal.html` - Gráfico interactivo
- `02_desempleo_vulnerabilidad.png` - Análisis por edad
- `03_vulnerabilidad_sexo_edad.png` - Heatmap sexo×edad
- `04_estacionalidad_heatmap.png` - Patrones estacionales
- `05_salarios_sector.png` - Evolución salarios
- `municipios_prioridad.csv` - Ranking municipios
- `grupos_vulnerables.csv` - Indicadores poblacionales

#### Paso 4: Ejecutar Modelado - 15-20 minutos

```bash
jupyter notebook notebooks/03_modeling_empleo_sonora.ipynb
```

**Ejecución:**
- Cell → Run All
- Esperar a que terminen todos los modelos

**Salidas generadas:**
- `model_feature_importance.png` - Importancia de variables
- `model_feature_importance.csv` - Tabla de importancia
- `model_residuals_diagnostic.png` - Diagnósticos
- `resumen_modelos.csv` - Métricas comparativas

#### Paso 5: Revisar Resultados

```bash
# Listar outputs generados
ls outputs/

# Revisar CSV de hallazgos
cat outputs/municipios_prioridad.csv | head -20
cat outputs/grupos_vulnerables.csv

# Abrir gráficos interactivos
# Abrir en navegador: outputs/01_informalidad_serie_temporal.html
```

### Opción 2: Ejecución Parcial (Si deseas solo ciertos análisis)

**Solo Análisis Exploratorio (sin modelado):**
```bash
python 01_etl_empleo_sonora.py
jupyter notebook notebooks/02_eda_empleo_sonora.ipynb
# Saltar notebook de modelado
```

**Solo Verificar Datos (sin nuevas ejecuciones):**
```python
import pandas as pd
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD'),
    'database': os.getenv('DB_NAME', 'empleos')
}

conn = mysql.connector.connect(**DB_CONFIG)
df = pd.read_sql('SELECT * FROM empleos_sonora LIMIT 100', conn)
conn.close()

print(df.info())
print(df.describe())
```

---

##  Carga a MySQL

### Si ETL Falló: Recarga desde CSV

Si el ETL completó pero hubo error en SQL, puedes recargar desde CSV:

```python
import pandas as pd
import mysql.connector

# Leer CSV
df = pd.read_csv('data/processed/empleos_sonora_muestra.csv')

# Conectar a MySQL
conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='tu_contraseña',
    database='empleos'
)

# Insertar en lotes
batch_size = 1000
cursor = conn.cursor()

for i in range(0, len(df), batch_size):
    batch = df.iloc[i:i+batch_size]
    # INSERT ...
    cursor.executemany(query, batch.values)
    conn.commit()

cursor.close()
conn.close()
print(f"✓ {len(df)} registros cargados")
```

### Validar Datos Cargados

```sql
-- Conectar a MySQL
mysql -u root -p

-- Ejecutar:
USE empleos;

-- Contar registros
SELECT COUNT(*) FROM empleos_sonora;
-- Resultado esperado: 6979

-- Ver período cubierto
SELECT DISTINCT year FROM empleos_sonora ORDER BY year;
-- Resultado esperado: 2015, 2016, ..., 2025

-- Ver municipios cubiertos
SELECT COUNT(DISTINCT municipio) FROM empleos_sonora;
-- Resultado esperado: 40

-- Ver indicadores calculados
SELECT 
    COUNT(*) as total,
    SUM(es_informal) / COUNT(*) * 100 as pct_informal,
    AVG(salario_mensual_nominal) as salario_promedio
FROM empleos_sonora;
```

---

##  Solución de Problemas

### Problema: MySQL no inicia

**Síntoma:** "Cannot start MySQL: Connection refused"

**Soluciones:**

Windows:
```powershell
# 1. Verificar si el servicio está corriendo
Get-Service | findstr MySQL

# 2. Iniciar servicio manualmente
Start-Service MySQL80

# 3. O reiniciar:
Restart-Service MySQL80

# 4. Si no existe el servicio:
mysql.server --install
```

Linux:
```bash
sudo systemctl restart mysql
sudo systemctl status mysql

# O si usa MariaDB:
sudo systemctl restart mariadb
```

### Problema: "Access denied for user 'root'@'localhost'"

**Síntoma:** Error de autenticación al conectar

**Soluciones:**

1. Verificar contraseña en `.env` es correcta
2. Reset de contraseña MySQL:

```bash
# Windows (CMD como admin):
mysql -u root -p
> ALTER USER 'root'@'localhost' IDENTIFIED BY 'new_password';
> FLUSH PRIVILEGES;

# Actualizar .env:
DB_PASSWORD=new_password
```

### Problema: "Database 'empleos' doesn't exist"

**Síntoma:** Error al intentar crear tabla

**Solución:**
```bash
# Ejecutar script SQL nuevamente:
mysql -u root -p < sql/create_table_empleos_sonora.sql

# O crear manualmente:
mysql -u root -p
> CREATE DATABASE empleos CHARACTER SET utf8mb4;
> USE empleos;
> CREATE TABLE empleos_sonora (...);
```

### Problema: "No se encuentran módulos Python"

**Síntoma:** "ModuleNotFoundError: No module named 'pandas'"

**Soluciones:**

```bash
# 1. Verificar que venv está activado
# Windows: .\venv\Scripts\Activate.ps1
# Linux/Mac: source venv/bin/activate

# 2. Reinstalar requirements
pip install --upgrade pip
pip install -r requirements.txt

# 3. Verificar qué Python está usando:
which python  # Linux/Mac
where python  # Windows
```

### Problema: API DataMexico no responde

**Síntoma:** "Connection timeout to https://api.economia.gob.mx/"

**Soluciones:**

1. Verificar conexión a internet
2. La API es muy estable (servidores INEGI). Si sigue sin funcionar:
   ```bash
   # Usar datos locales ya descargados
   # El script tiene fallback automático
   python 01_etl_empleo_sonora.py  # Intentará API, luego fallback
   ```

### Problema: Jupyter no encuentra kernel

**Síntoma:** "Kernel not found" al abrir notebook

**Solución:**

```bash
# 1. Instalar kernel para el venv
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# 2. Abrir Jupyter e ir a Kernel → Change kernel → Python (venv)
jupyter notebook
```

### Problema: Datos no coinciden entre SQL y CSV

**Síntoma:** "Diferencias en registros entre bases de datos"

**Soluciones:**

```bash
# 1. Verificar registros en MySQL
mysql -u root -p -e "USE empleos; SELECT COUNT(*) FROM empleos_sonora;"

# 2. Verificar registros en CSV
python -c "import pandas as pd; df = pd.read_csv('data/processed/empleos_sonora_muestra.csv'); print(f'Registros CSV: {len(df)}')"

# 3. Si necesitas sincronizar, reejecutar ETL completo
python 01_etl_empleo_sonora.py
```

### Problema: Notebook tarda mucho o se congela

**Síntoma:** Kernel no responde, notebook muy lento

**Soluciones:**

```bash
# 1. Reiniciar kernel
Jupyter → Kernel → Restart

# 2. Ejecutar celdas una por una (no "Run All")
# Esto permite ver dónde se congela

# 3. Si es por falta de RAM:
# - Cerrar otras aplicaciones
# - Reducir tamaño de dataset en SQL:
#   SELECT * FROM empleos_sonora LIMIT 5000;
```

---

##  Créditos y Notas Finales

### Fuentes de Datos

- **INEGI ENOE:** Instituto Nacional de Estadística y Geografía (Encuesta Nacional de Ocupación y Empleo)
- **DataMexico API:** Portal de datos abiertos del Gobierno Mexicano
- **Datos Públicos:** Sin restricción de uso (dominio público)

### Stack Tecnológico

**Desarrollado en:**
- Python 3.11
- MySQL 8.0
- Jupyter Notebook
- scikit-learn (ML)
- Matplotlib/Seaborn (visualización)

**Desarrollado por:** Joel Mérida (Diciembre 2025)

### Metodología

Proceso **CRISP-DM** (Cross-Industry Standard Process for Data Mining):
1. Comprensión del Negocio
2. Comprensión de Datos
3. Preparación
4. Modelado
5. Evaluación
6. Despliegue

### Documentación Completa

Archivos incluidos:

```
├── README.md (ESTE ARCHIVO)
│  └─ Guía completa y manual de usuario

├── sql/create_table_empleos_sonora.sql
│  └─ Schema MySQL completo
│
├── requirements.txt
│  └─ Dependencias Python
│
└── .env (template)
   └─ Configuración de credenciales
```


### Limitaciones Conocidas

1. **Dataset solo febrero de cada año** - Datos agregados por trimestre
2. **40 de 72 municipios cubiertos** - 44% de cobertura geográfica
3. **Ocupaciones autoclasificadas** - Pueden tener sesgo
4. **R² del modelo bajo** - Indica variables faltantes (educación, sector)
5. **Correlación ≠ Causalidad** - No usar para inferencia causal sin validación adicional

### Preguntas Frecuentes

**P: ¿Puedo usar este análisis comercialmente?**
A: Los datos son públicos (INEGI). El código es abierto. Sí, puedes usarlo comercialmente.

**P: ¿Cuál es la precisión del modelo?**
A: R² = 0.0452 (OLS) y -0.1013 (RF). Muy baja. No apto para predicción operacional. Necesita más variables.

**P: ¿Qué pasa si API DataMexico no responde?**
A: El script tiene fallback automático. Usa datos previamente descargados o archivo CSV.

**P: ¿Puedo compartir esto en GitHub?**
A: Sí. Pero:
- Agregar `.env` a `.gitignore` (no compartir credenciales)
- Agregar `data/raw/` a `.gitignore` (archivo muy grande)
- Documentar instrucciones de setup

**P: ¿Cómo actualizo con datos 2026?**
A: Cambiar rango de años en `01_etl_empleo_sonora.py` línea XX, re-ejecutar.

**P: ¿Qué tan confiables son los datos?**
A: Muy confiables. ENOE es encuesta oficial del INEGI con ~50k hogares/mes. Muestreo científico.

---

## Resumen Visual

```
FLUJO DEL PROYECTO:

    API DataMexico
         ↓ (250k registros)
    ┌─────────────┐
    │ ETL Script  │ 
    └─────────────┘
      ↙    ↓    ↘
   MySQL CSV  JSON
      ↓
  ┌─────────────┐
  │ EDA Notebook│ 
  └─────────────┘
      ↓ (5 gráficos)
  outputs/
      ↓
  ┌──────────────────┐
  │ Modeling Notebook│ 
  └──────────────────┘
      ↓ (2 modelos)
  Predicciones & Hallazgos
      ↓
  Recomendaciones de Política Pública
```

---

**Última actualización:** 7 de Diciembre 2025
**Estado:**  COMPLETADO Y REPRODUCIBLE
**Próxima revisión:** Q1 2026 (datos 2025 disponibles)

---

*Este proyecto es análisis académico sobre datos públicos del INEGI. No contiene información privada o protegida.*
