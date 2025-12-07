#  Flujo de Ejecución del Proyecto

**Tiempo total estimado:** 90-120 minutos (primera ejecución)

---

##  Orden de Ejecución

### **PASO 1: Preparación del Entorno (5-10 minutos)**

#### 1.1 Clonar/Descargar proyecto
```bash
cd c:\Users\joel_\Downloads\Intro_final
```

#### 1.2 Crear entorno virtual Python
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

#### 1.3 Instalar dependencias
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Verificar instalación:**
```bash
python -c "import pandas; import mysql.connector; import jupyter; print('✓ OK')"
```

---

### **PASO 2: Configurar MySQL (10-15 minutos)**

#### 2.1 Verificar MySQL está corriendo

**Windows:**
```powershell
Get-Service MySQL80  # Debe mostrar "Running"
Start-Service MySQL80  # Si no corre
```

**Linux:**
```bash
sudo systemctl status mysql
sudo systemctl start mysql  # Si no corre
```

**Todos los SO - Verificación rápida:**
```bash
mysql -u root -p -e "SELECT VERSION();"
# Ingresar contraseña cuando se solicite
```

#### 2.2 Crear archivo `.env` con credenciales

En la raíz del proyecto (`Intro_final/`), crear archivo `.env`:

```ini
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=tu_contraseña_aqui
DB_NAME=empleos
```

 **IMPORTANTE:** Agregar `.env` a `.gitignore` para no compartir credenciales

```bash
echo ".env" >> .gitignore
```

#### 2.3 Crear base de datos MySQL

```bash
mysql -u root -p < sql/create_table_empleos_sonora.sql
```

**Verificar creación:**
```bash
mysql -u root -p -e "USE empleos; SHOW TABLES; DESC empleos_sonora; SELECT COUNT(*) FROM empleos_sonora;"
```

**Resultado esperado:**
```
Table: empleos_sonora
Columns: 33 (year, quarter_str, mes, municipio, ..., es_mujer, es_hombre)
Records: 0 (vacía, se llenará en paso 3)
```

---

### **PASO 3: Extraer y Cargar Datos (25-35 minutos)**  **CRÍTICO**

#### 3.1 Ejecutar script ETL principal

```bash
python 01_etl_empleo_sonora.py
```

**Qué hace:**
1. Descarga datos desde API DataMexico (~5-10 min)
2. Procesa y limpia datos (~5 min)
3. Inserta en MySQL (~10 min)
4. Genera archivos Parquet + CSV (~3 min)

**Salida esperada:**
```
✓ Conectado a MySQL
✓ 250,000 registros descargados desde API
✓ Datos filtrados: 6,979 registros (Sonora, 2015-2025)
✓ Datos normalizados y validados
✓ 6,979 registros insertados en tabla empleos_sonora
✓ Archivos generados:
  - data/raw/employments_tess_20251207_120000.json (96 MB)
  - data/processed/empleos_sonora_agregado.parquet (30 MB)
  - data/processed/empleos_sonora_muestra.csv (5 MB)
✓ Proceso completado en 28 minutos
```

**Archivo de log:** `etl_empleo.log`

#### 3.2 Verificar carga en MySQL

```bash
mysql -u root -p -e "USE empleos; SELECT COUNT(*) as total_registros FROM empleos_sonora;"
```

**Debe mostrar: 6979**

---

### **PASO 4: Análisis Exploratorio (15-20 minutos)** 

#### 4.1 Abrir Jupyter Notebook

```bash
jupyter notebook
```

Se abrirá navegador automáticamente en `http://localhost:8888`

#### 4.2 Ejecutar notebook de EDA

Navegar a: `notebooks/02_eda_empleo_sonora.ipynb`

1. Click en el notebook
2. Kernel → Change kernel → Python (venv)
3. Cell → Run All (o presionar Ctrl+Shift+Enter)
4. Esperar a que terminen todas las celdas (5-10 minutos)

**Salidas generadas en `outputs/`:**
- `01_informalidad_serie_temporal.html` - Gráfico interactivo
- `02_desempleo_vulnerabilidad.png` - Análisis por edad
- `03_vulnerabilidad_sexo_edad.png` - Heatmap
- `04_estacionalidad_heatmap.png` - Patrones temporales
- `05_salarios_sector.png` - Evolución salarios
- `municipios_prioridad.csv` - Top municipios
- `grupos_vulnerables.csv` - Indicadores poblacionales

---

### **PASO 5: Modelado Predictivo (15-20 minutos)** 

#### 5.1 Ejecutar notebook de modelado

En Jupyter, abrir: `notebooks/03_modeling_empleo_sonora.ipynb`

1. Cell → Run All
2. Esperar a que terminen modelos (8-12 minutos)

**Salidas generadas:**
- `model_feature_importance.png` - Gráfico importancia
- `model_feature_importance.csv` - Tabla importancia
- `model_residuals_diagnostic.png` - Diagnósticos (4 gráficos)
- `resumen_modelos.csv` - Métricas comparativas

**Modelos ejecutados:**
- Regresión Lineal (OLS)
- Random Forest (100 trees)

---

### **PASO 6: Revisar Resultados (10-15 minutos)** 

#### 6.1 Revisar gráficos generados

```bash
# Listar archivos
ls outputs/

# Abrir gráficos (depende del SO):
# Windows: start outputs\01_informalidad_serie_temporal.html
# Linux: xdg-open outputs/01_informalidad_serie_temporal.html
# macOS: open outputs/01_informalidad_serie_temporal.html
```

#### 6.2 Revisar hallazgos en CSV

```bash
# Municipios con más informalidad
cat outputs/municipios_prioridad.csv | head -15

# Grupos vulnerables
cat outputs/grupos_vulnerables.csv
```

#### 6.3 Revisar métricas del modelo

```bash
cat outputs/resumen_modelos.csv
```

---

##  Flujo Visual

```
┌─────────────────────────────────────────────────────────────────┐
│                   PROYECTO EMPLEO SONORA                         │
│                   Flujo de Ejecución                             │
└─────────────────────────────────────────────────────────────────┘

PASO 1: PREPARACIÓN
├─ Crear venv
├─ Instalar requirements.txt
└─ Verificar librerías

        ↓

PASO 2: CONFIGURACIÓN 
├─ MySQL corriendo
├─ Archivo .env con credenciales
└─ Base de datos creada (vacia)

        ↓

PASO 3: ETL
├─ 01_etl_empleo_sonora.py
│  ├─ Descarga API (5-10 min)
│  ├─ Limpia datos (5 min)
│  ├─ Inserta MySQL (10 min)
│  └─ Genera Parquet+CSV (3 min)
└─ MySQL tiene 6,979 registros

        ↓

PASO 4: EDA  
├─ jupyter notebook
├─ 02_eda_empleo_sonora.ipynb
├─ Run All
└─ Genera 5+ gráficos + CSVs

        ↓

PASO 5: MODELADO 
├─ 03_modeling_empleo_sonora.ipynb
├─ Run All
├─ Entrena OLS + Random Forest
└─ Genera importancia features + diagnósticos

        ↓

PASO 6: RESULTADOS (10-15 min) 📈
├─ Revisar gráficos en outputs/
├─ Leer hallazgos en CSVs
└─ Interpretar modelos

        ↓

 PROYECTO COMPLETADO
```

---

## ⏱ Cronograma Detallado

| Paso | Tarea | Duración | Cumulative |
|------|-------|----------|-----------|
| 1 | Preparación entorno | 5-10 min | 5-10 min |
| 2 | Configuración MySQL | 10-15 min | 15-25 min |
| 3 | ETL (descarga+carga) | 25-35 min | 40-60 min |
| 4 | EDA (gráficos) | 15-20 min | 55-80 min |
| 5 | Modelado (ML) | 15-20 min | 70-100 min |
| 6 | Revisión resultados | 10-15 min | 80-115 min |
| **TOTAL** | | | **90-120 min** |

---

## 🔧 Solución de Problemas

### Si falla PASO 1 (Entorno)

```bash
# Limpiar e reinstalar
deactivate
rmdir venv  # o rm -rf venv (Linux)
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows
source venv/bin/activate    # Linux
pip install -r requirements.txt
```

### Si falla PASO 2 (MySQL)

```bash
# Verificar que MySQL corre
mysql -u root -p -e "SELECT 1;"

# Si no funciona, reiniciar servicio:
# Windows:
Restart-Service MySQL80

# Linux:
sudo systemctl restart mysql

# Crear base de datos manualmente:
mysql -u root -p
> CREATE DATABASE empleos CHARACTER SET utf8mb4;
> USE empleos;
> SOURCE sql/create_table_empleos_sonora.sql;
> EXIT;
```

### Si falla PASO 3 (ETL)

```bash
# 1. Verificar conexión MySQL
python 00_diagnostico_sql.py

# 2. Verificar .env está correcto
cat .env

# 3. Si API no responde, usar datos locales:
# El script intenta fallback automáticamente

# 4. Si sigue fallando, ejecutar diagnostic:
python 00_diagnostico_sql.py
```

### Si falla PASO 4-5 (Notebooks)

```bash
# 1. Reiniciar kernel Jupyter
# En Jupyter: Kernel → Restart

# 2. O desde terminal:
jupyter notebook --ip=127.0.0.1 --no-browser

# 3. Si RAM insuficiente:
# Cerrar otras aplicaciones
# O reducir dataset: LIMIT 5000 en SQL
```

---

##  Checklist de Ejecución

Antes de empezar:
- [ ] Python 3.8+ instalado
- [ ] MySQL 8.0+ corriendo
- [ ] Archivo `.env` con credenciales
- [ ] `requirements.txt` instalado
- [ ] Conexión a internet (para descargar datos)

Durante ejecución:
- [ ] PASO 1: venv activado
- [ ] PASO 2: MySQL con base de datos creada
- [ ] PASO 3: ETL completado sin errores
- [ ] PASO 3: `etl_empleo.log` muestra "✓ ETL COMPLETADO"
- [ ] PASO 3: MySQL tiene 6,979 registros
- [ ] PASO 4: Notebook EDA ejecutado sin errores
- [ ] PASO 4: Carpeta `outputs/` tiene 7+ archivos
- [ ] PASO 5: Notebook Modelado ejecutado sin errores
- [ ] PASO 5: Feature importance generado
- [ ] PASO 6: Todos los resultados revisados

---



