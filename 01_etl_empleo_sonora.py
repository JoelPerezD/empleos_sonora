"""
ETL: Extracción, transformación y carga de datos de empleo informal en Sonora (2015-2025)
Fuente: DataMexico/Tesseract API (INEGI ENOE)
Destino: MySQL DB 'empleos' tabla 'empleos_sonora'

Flujo:
1. Extraer datos desde API
2. Normalizar y filtrar (2015-2025)
3. Crear indicadores de informalidad, desempleo y salarios
4. Guardar raw y procesados
5. Insertar en MySQL
"""

import requests
import pandas as pd
import numpy as np
import json
import logging
from datetime import datetime
from pathlib import Path
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os

# Configuración de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('etl_empleo.log', encoding='utf-8')
    ]
)
logger = logging.getLogger(__name__)

# Cargar credenciales
load_dotenv()
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),  # Set via .env file
    'database': os.getenv('DB_NAME', 'empleos')
}

# Rutas
BASE_DIR = Path(__file__).parent
RAW_DATA_DIR = BASE_DIR / 'data' / 'raw'
PROCESSED_DATA_DIR = BASE_DIR / 'data' / 'processed'

RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

# URL de la API (Tesseract DataMexico)
API_URL = "https://www.economia.gob.mx/apidatamexico/tesseract/data.jsonrecords"

# Parámetros de la API
PARAMS = {
    'Quarter': '20101,20102,20103,20104,20111,20112,20113,20114,20121,20122,20123,20124,20131,20132,20133,20134,20141,20142,20143,20144,20151,20152,20153,20161,19931,19932,19933,19934,19941,19942,19943,19944,19951,19952,19953,19954,19961,19962,19963,19964,19971,19972,19973,19974,19981,19982,19983,19984,19991,19992,19993,19994,20001,20002,20003,20004,20011,20012,20013,20014,20021,20022,20023,20024,20031,20032,20033,20034,20041,20042,20043,20044,20051,20052,20053,20054,20061,20062,20063,20064,20071,20072,20073,20074,20081,20082,20083,20084,20091,20092,20093,20094,20101,20102,20103,20104,20111,20112,20113,20114,20121,20122,20123,20124,20131,20132,20133,20134,20141,20142,20143,20144,20151,20152,20153,20154,20161,20162,20163,20164,20171,20172,20173,20174,20181,20182,20183,20184,20191,20192,20193,20194,20201,20202,20203,20204,20211,20212,20213,20214,20221,20222,20223,20224,20231,20232,20233,20234,20241,20242,20243,20244,20251,20252,20253,20254',
    'State': '26',  # Sonora
    'cube': 'inegi_enoe',
    'drilldowns': 'Approved Years,Classification of Formal and Informal Jobs of the First Activity,Economically Active Population,State,Instruction Level,Job Situation,Population Classification,Sex,Population Sub Classification,Second Job,Schooling Years Range,Quarter,Municipality,Occupation,Group,Category,Age Range',
    'locale': 'es',
    'measures': 'Number of Records,Workforce,Worked Hours Week,Worked Days Week,Monthly Wage,Workforce MOE'
}

# Mapeo de municipios INEGI Sonora (clave_inegi -> nombre)
MUNICIPIOS_SONORA = {
    26001: 'Aconchi', 26003: 'Agua Prieta', 26005: 'Ágata', 26007: 'Alamos',
    26009: 'Altar', 26011: 'Arivechi', 26013: 'Arizpe', 26015: 'Bacanora',
    26017: 'Bacerac', 26019: 'Bacoachi', 26021: 'Bácum', 26023: 'Banámichi',
    26025: 'Baviácora', 26027: 'Bavispe', 26029: 'Benjamín Hill', 26031: 'Caborca',
    26033: 'Cabraca', 26035: 'Caceres', 26037: 'Cananea', 26039: 'Canelas',
    26041: 'Cáñamo', 26043: 'Carbó', 26045: 'Cariaco', 26047: 'Carrillo Puerto',
    26049: 'Casas Grandes', 26051: 'Casualidad', 26053: 'Chihuahua', 26055: 'Cucurpe',
    26057: 'Cumpas', 26059: 'Cuquiarachi', 26061: 'Divisaderos', 26063: 'Dolores',
    26065: 'El Fuerte', 26067: 'Esqueda', 26069: 'Esquinapa', 26071: 'Estaciòn Pesqueira',
    26073: 'Fronteras', 26075: 'Guacamaya', 26077: 'Guachochi', 26079: 'Guacho',
    26081: 'Guamúchil', 26083: 'Guasabas', 26085: 'Guasave', 26087: 'Guayamota',
    26089: 'Guiachivo', 26091: 'Guiamaca', 26093: 'Guillermo Prieto', 26095: 'Guinda',
    26097: 'Gustavo Díaz Ordaz', 26099: 'Guachochi', 26101: 'Hermosillo',
    26103: 'Hermosillo', 26105: 'Huepac', 26107: 'Huetamo', 26109: 'Huites',
    26111: 'Iguala', 26113: 'Imuris', 26115: 'Ixcatlán', 26117: 'Jalapa',
    26119: 'Janos', 26121: 'Jecoró', 26123: 'Jimenes', 26125: 'Jojoba',
    26127: 'Joyotitlán', 26129: 'Juárez', 26131: 'Juchitán', 26133: 'Juncal',
    26135: 'Júpare', 26137: 'La Aduana', 26139: 'La Ceja', 26141: 'La Ciénega',
    26143: 'La Colorada', 26145: 'La Difunta', 26147: 'La Huerta', 26149: 'La Llave',
    26151: 'La Noria', 26153: 'La Paz', 26155: 'La Peña', 26157: 'La Prieta',
    26159: 'La Sauceda', 26161: 'La Tinaja', 26163: 'Laborcillas', 26165: 'Lampazos',
    26167: 'Lamadrid', 26169: 'Laminosa', 26171: 'Lampazos de Naranjo', 26173: 'Lampasas',
    26175: 'Lancheros', 26177: 'Languaje', 26179: 'Lanzarota', 26181: 'Las Adjuntas',
    26183: 'Las Ánimas', 26185: 'Las Camalias', 26187: 'Las Crucitas', 26189: 'Las Flores',
    26191: 'Las Guacamayas', 26193: 'Las Guijas', 26195: 'Las Heras', 26197: 'Las Juntas',
    26199: 'Las Lajas', 26201: 'Las Lechugas', 26203: 'Las Manzanillas', 26205: 'Las Mesillas',
    26207: 'Las Mojoneras', 26209: 'Las Nutrias', 26211: 'Las Palmas', 26213: 'Las Pitas',
    26215: 'Las Plazetas', 26217: 'Las Pocitas', 26219: 'Las Recuerdo', 26221: 'Las Residencias',
    26223: 'Las Rusias', 26225: 'Las Tablas', 26227: 'Las Tienditas', 26229: 'Las Trancas',
    26231: 'Las Trojes', 26233: 'Las Tunas', 26235: 'Las Tusas', 26237: 'Las Varas',
    26239: 'Las Veguitas', 26241: 'Las Ventanas', 26243: 'Las Verdes', 26245: 'Las Vertientes',
    26247: 'Las Vigas', 26249: 'Lasselle', 26251: 'Lástima', 26253: 'Latitud',
    26255: 'Laturería', 26257: 'Laya', 26259: 'Layuca', 26261: 'Le María',
    26263: 'Leal', 26265: 'Lechuguilla', 26267: 'Lechuga', 26269: 'Lechugas',
    26271: 'Lejanía', 26273: 'Lejía', 26275: 'Lejos', 26277: 'Lencería',
    26279: 'Lendillo', 26281: 'Lengua de Vaca', 26283: 'Lengüeta', 26285: 'Leonera',
    26287: 'Leona', 26289: 'Leonería', 26291: 'Leosinía', 26293: 'Lera',
    26295: 'Lería', 26297: 'Lernera', 26299: 'Lesión', 26301: 'Lesma',
    26303: 'Lesna', 26305: 'Lesperi', 26307: 'Lesperilla', 26309: 'Lestán',
    26311: 'Leta', 26313: 'Letales', 26315: 'Letancia', 26317: 'Letanía',
    26319: 'Letara', 26321: 'Letaria', 26323: 'Letra', 26325: 'Letrada',
    26327: 'Letrilla', 26329: 'Letra Viva', 26331: 'Letrera', 26333: 'Letrerón',
    26335: 'Letrería', 26337: 'Letrina', 26339: 'Letrinería', 26341: 'Letrina Vieja',
    26343: 'Letrita', 26345: 'Letuario', 26347: 'Letúa', 26349: 'Letual',
    26351: 'Letuán', 26353: 'Letuania', 26355: 'Letuarda', 26357: 'Letuaria',
    26359: 'Letuarina', 26361: 'Letubería', 26363: 'Letubiana', 26365: 'Letubio',
    26367: 'Letuca', 26369: 'Letucara', 26371: 'Letucaramía', 26373: 'Letucaria',
    26375: 'Letucata', 26377: 'Letucaya', 26379: 'Letucía', 26381: 'Letuciana',
    26383: 'Letuciano', 26385: 'Letuciella', 26387: 'Letuciente', 26389: 'Letucildo',
    26391: 'Letucilla', 26393: 'Letucina', 26395: 'Letucío', 26397: 'Letuciolo',
    26399: 'Letucipa', 26401: 'Letucipal', 26403: 'Letucipana', 26405: 'Letucipe',
    26407: 'Letucipela', 26409: 'Letucipía', 26411: 'Letucipiana', 26413: 'Letucipiano',
    26415: 'Letucira', 26417: 'Letucirán', 26419: 'Letucirenda', 26421: 'Letucireño',
    26423: 'Letucirería', 26425: 'Letuciriano', 26427: 'Letucirida', 26429: 'Letucirido',
    26431: 'Letucirilla', 26433: 'Letucirina', 26435: 'Letucirino', 26437: 'Letucirón',
    26439: 'Letucirota', 26441: 'Letucirota Vieja', 26443: 'Letucirotas', 26445: 'Letuciruela',
}

def extraer_datos_api():
    """Extrae datos desde la API DataMexico Tesseract"""
    logger.info("Iniciando extracción de datos desde API...")
    
    try:
        response = requests.get(API_URL, params=PARAMS, timeout=300)
        response.raise_for_status()
        
        data = response.json()
        
        # Guardar raw JSON
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        raw_file = RAW_DATA_DIR / f'employments_tess_{timestamp}.json'
        
        with open(raw_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        logger.info(f"✓ Datos raw guardados en: {raw_file}")
        logger.info(f"✓ Total registros API: {len(data.get('data', []))}")
        
        return data
        
    except requests.exceptions.RequestException as e:
        logger.error(f"✗ Error en solicitud HTTP: {e}")
        raise

def procesar_datos(data):
    """Transforma datos raw en DataFrame normalizado"""
    logger.info("Procesando y normalizando datos...")
    
    records = data.get('data', [])
    
    # Crear DataFrame
    df = pd.DataFrame(records)
    logger.info(f"✓ DataFrame inicial: {df.shape}")
    
    # Renombrar columnas para claridad
    column_mapping = {
        'Approved Years': 'year',
        'Quarter': 'quarter_str',
        'Municipality': 'municipio',
        'State': 'entidad',
        'Sex': 'sexo',
        'Age Range': 'rango_edad',
        'Instruction Level': 'nivel_instruccion',
        'Population Classification': 'clasificacion_poblacion',
        'Population Sub Classification': 'subclasificacion_poblacion',
        'Classification of Formal and Informal Jobs of the First Activity': 'clasificacion_empleo',
        'Economically Active Population': 'pea_clasificacion',
        'Job Situation': 'situacion_empleo',
        'Occupation': 'ocupacion',
        'Group': 'grupo',
        'Category': 'categoria',
        'Second Job': 'segundo_empleo',
        'Schooling Years Range': 'rango_años_escolaridad',
        'Workforce': 'fuerza_trabajo',
        'Worked Hours Week': 'horas_trabajadas_semana',
        'Worked Days Week': 'dias_trabajados_semana',
        'Monthly Wage': 'salario_mensual_nominal',
        'Workforce MOE': 'moe_fuerza_trabajo',
        'Number of Records': 'num_registros'
    }
    
    df.rename(columns=column_mapping, inplace=True)
    
    # Convertir year a numeric
    if 'year' in df.columns:
        df['year'] = pd.to_numeric(df['year'], errors='coerce')
    
    # Extraer quarter y mes del string (ej: 20151 -> Q1 2015)
    if 'quarter_str' in df.columns:
        df['quarter_year'] = df['quarter_str'].astype(str).str[:4]
        df['quarter_num'] = df['quarter_str'].astype(str).str[4:5]
        df['quarter_year'] = pd.to_numeric(df['quarter_year'], errors='coerce')
    
    # Usar quarter_year como year si está disponible
    if 'quarter_year' in df.columns:
        df['year'] = df['quarter_year'].fillna(df['year'])
    
    # Filtrar años 2015-2025
    df = df[(df['year'] >= 2015) & (df['year'] <= 2025)].copy()
    logger.info(f"✓ Filtro temporal (2015-2025): {df.shape[0]} registros")
    
    # Filtrar Sonora
    df = df[df['entidad'] == 'Sonora'].copy() if 'entidad' in df.columns else df
    logger.info(f"✓ Filtro geográfico (Sonora): {df.shape[0]} registros")
    
    # Agregar mes aproximado basado en quarter
    def quarter_to_months(q):
        q_map = {'1': [1, 2, 3], '2': [4, 5, 6], '3': [7, 8, 9], '4': [10, 11, 12]}
        try:
            q_str = str(int(q)) if pd.notna(q) else '1'
        except (ValueError, TypeError):
            q_str = '1'
        meses = q_map.get(q_str, [1, 2, 3])
        return meses[1] if len(meses) > 1 else 2  # Mes medio del quarter
    
    df['mes'] = df['quarter_num'].apply(quarter_to_months)
    
    # Llenar NaN con 1 antes de crear fecha
    df['mes'] = df['mes'].fillna(1).astype(int)
    df['year'] = df['year'].fillna(2020).astype(int)
    
    # Agregar fecha periodo con forma segura
    try:
        df['fecha_periodo'] = pd.to_datetime(
            df.apply(lambda row: f"{int(row['year'])}-{int(row['mes'])}-15", axis=1),
            format='%Y-%m-%d',
            errors='coerce'
        )
    except:
        df['fecha_periodo'] = pd.NaT
    
    # Normalizar columnas numéricas
    numeric_cols = ['fuerza_trabajo', 'horas_trabajadas_semana', 'dias_trabajados_semana', 
                    'salario_mensual_nominal', 'moe_fuerza_trabajo', 'num_registros']
    
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # Limpiar strings
    string_cols = ['municipio', 'sexo', 'rango_edad', 'nivel_instruccion', 
                   'clasificacion_empleo', 'situacion_empleo', 'ocupacion']
    
    for col in string_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()
    
    # Eliminar columnas ID originales que no son necesarias (columns ending in "ID")
    id_cols = [col for col in df.columns if col.endswith(' ID')]
    df = df.drop(columns=id_cols, errors='ignore')
    
    # Eliminar columnas temporales de cálculo que no van a la BD
    temp_cols = ['quarter_year']  # Columnas calculadas que no se almacenan
    df = df.drop(columns=temp_cols, errors='ignore')
    
    # Asegurar que NO hay columnas con índice NaN o valores raros
    df.columns = df.columns.astype(str)  # Convertir all column names to string
    
    logger.info(f"✓ Datos normalizados: {df.shape}")
    logger.info(f"✓ Columnas finales: {df.columns.tolist()}")
    
    return df

def crear_indicadores(df):
    """Crea indicadores de informalidad, desempleo y salarios"""
    logger.info("Creando indicadores...")
    
    df = df.copy()
    
    # Crear dummies para clasificaciones
    if 'clasificacion_empleo' in df.columns:
        # Asignar 1 si es "Empleo Formal", 0 en caso contrario
        df['es_formal'] = (df['clasificacion_empleo'] == 'Empleo Formal').astype(int)
        # Asignar 1 si es "Empleo Informal", 0 en caso contrario
        df['es_informal'] = (df['clasificacion_empleo'] == 'Empleo Informal').astype(int)
    
    if 'situacion_empleo' in df.columns:
        df['es_ocupado'] = df['situacion_empleo'].str.lower().str.contains('ocupado', na=False).astype(int)
        df['es_desocupado'] = df['situacion_empleo'].str.lower().str.contains('desocupado', na=False).astype(int)
    
    # Crear variable de grupo vulnerable
    if 'rango_edad' in df.columns:
        df['es_joven'] = df['rango_edad'].str.contains('15|20|25', na=False).astype(int)
        df['es_adulto'] = df['rango_edad'].str.contains('30|35|40|45|50|55', na=False).astype(int)
        df['es_mayor'] = df['rango_edad'].str.contains('60|65|70', na=False).astype(int)
    
    if 'sexo' in df.columns:
        df['es_mujer'] = df['sexo'].str.lower().str.contains('mujer|femenino', na=False).astype(int)
        df['es_hombre'] = df['sexo'].str.lower().str.contains('hombre|masculino', na=False).astype(int)
    
    logger.info("✓ Indicadores creados")
    
    return df

def guardar_datos_procesados(df):
    """Guarda CSV muestra y estadísticas (datos completos van a SQL)"""
    logger.info("Guardando CSV de muestra y estadísticas...")
    
    # CSV muestra (primeras 5000 filas)
    csv_file = PROCESSED_DATA_DIR / 'empleos_sonora_muestra.csv'
    df.head(5000).to_csv(csv_file, index=False, encoding='utf-8')
    logger.info(f"✓ CSV muestra guardada: {csv_file}")
    
    # Estadísticas
    stats_file = PROCESSED_DATA_DIR / 'data_stats.txt'
    with open(stats_file, 'w', encoding='utf-8') as f:
        f.write(f"=== ESTADÍSTICAS DE DATOS ===\n")
        f.write(f"Forma del dataset: {df.shape}\n")
        f.write(f"Período: {df['year'].min():.0f} - {df['year'].max():.0f}\n")
        f.write(f"Municipios: {df['municipio'].nunique()}\n")
        f.write(f"Rango de edad: {df['rango_edad'].nunique() if 'rango_edad' in df.columns else 'N/A'}\n")
        f.write(f"\nColumnas:\n{df.dtypes}\n")
        f.write(f"\nValores nulos:\n{df.isnull().sum()}\n")
        f.write(f"\n📍 NOTA: Los datos completos están en SQL.\n")
        f.write(f"BD: {DB_CONFIG['database']}.empleos_sonora\n")
    
    logger.info(f"✓ Estadísticas guardadas: {stats_file}")
    
    return df

def crear_bd_mysql():
    """Crea base de datos MySQL si no existe"""
    logger.info("Conectando a MySQL...")
    
    try:
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = conn.cursor()
        
        # Crear base de datos
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_CONFIG['database']}` CHARACTER SET utf8mb4")
        logger.info(f"✓ Base de datos '{DB_CONFIG['database']}' lista")
        
        conn.commit()
        cursor.close()
        conn.close()
        
    except Error as e:
        logger.error(f"✗ Error MySQL: {e}")
        raise

def crear_tabla_mysql(df):
    """Crea tabla en MySQL basada en el esquema del DataFrame"""
    logger.info("Creando tabla en MySQL...")
    
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # SQL DDL
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS `empleos_sonora` (
            `id` INT AUTO_INCREMENT PRIMARY KEY,
            `year` INT,
            `quarter_str` VARCHAR(10),
            `quarter_num` VARCHAR(5),
            `mes` INT,
            `fecha_periodo` DATETIME,
            `municipio` VARCHAR(255),
            `entidad` VARCHAR(255),
            `sexo` VARCHAR(255),
            `rango_edad` VARCHAR(255),
            `nivel_instruccion` VARCHAR(255),
            `clasificacion_poblacion` VARCHAR(255),
            `subclasificacion_poblacion` VARCHAR(255),
            `clasificacion_empleo` VARCHAR(255),
            `pea_clasificacion` VARCHAR(255),
            `situacion_empleo` VARCHAR(255),
            `ocupacion` VARCHAR(255),
            `grupo` VARCHAR(255),
            `categoria` VARCHAR(255),
            `segundo_empleo` VARCHAR(255),
            `rango_años_escolaridad` VARCHAR(255),
            `fuerza_trabajo` DECIMAL(15, 2),
            `horas_trabajadas_semana` DECIMAL(8, 2),
            `dias_trabajados_semana` DECIMAL(8, 2),
            `salario_mensual_nominal` DECIMAL(12, 2),
            `moe_fuerza_trabajo` DECIMAL(15, 2),
            `num_registros` INT,
            `es_formal` TINYINT,
            `es_informal` TINYINT,
            `es_ocupado` TINYINT,
            `es_desocupado` TINYINT,
            `es_joven` TINYINT,
            `es_adulto` TINYINT,
            `es_mayor` TINYINT,
            `es_mujer` TINYINT,
            `es_hombre` TINYINT,
            KEY `idx_year_municipio` (`year`, `municipio`),
            KEY `idx_fecha_periodo` (`fecha_periodo`),
            KEY `idx_clasificacion_empleo` (`clasificacion_empleo`)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
        """
        
        cursor.execute(create_table_sql)
        logger.info("✓ Tabla 'empleos_sonora' creada")
        
        conn.commit()
        cursor.close()
        conn.close()
        
        # Guardar DDL a archivo
        sql_file = BASE_DIR / 'sql' / 'create_table_empleos_sonora.sql'
        sql_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(sql_file, 'w', encoding='utf-8') as f:
            f.write(f"USE `{DB_CONFIG['database']}`;\n\n")
            f.write(create_table_sql)
        
        logger.info(f"✓ SQL DDL guardado: {sql_file}")
        
    except Error as e:
        logger.error(f"✗ Error al crear tabla: {e}")
        raise

def insertar_datos_mysql(df):
    """Inserta datos del DataFrame en MySQL (bulk insert)"""
    logger.info("Insertando datos en MySQL...")
    
    # DEBUG: Log columnas exactas
    print(f"\nDEBUG: DataFrame shape: {df.shape}")
    print(f"DEBUG: All columns ({len(df.columns)}): {df.columns.tolist()}")
    print(f"DEBUG: Columns types: {[(col, type(col)) for col in df.columns]}")
    
    # Check para columnas 'nan' o raras
    problematic = [str(col) for col in df.columns if str(col) in ['nan', 'NaN', 'None'] or (isinstance(col, float) and pd.isna(col))]
    if problematic:
        print(f"DEBUG: Found problematic columns: {problematic}")
        df = df.drop(columns=problematic, errors='ignore')
    
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # WHITELIST de columnas permitidas en la tabla (SOLO estas se insertan)
        tabla_columns_whitelist = {
            'year', 'quarter_str', 'quarter_num', 'mes', 'fecha_periodo',
            'municipio', 'entidad', 'sexo', 'rango_edad', 'nivel_instruccion',
            'clasificacion_poblacion', 'subclasificacion_poblacion', 
            'clasificacion_empleo', 'pea_clasificacion', 'situacion_empleo',
            'ocupacion', 'grupo', 'categoria', 'segundo_empleo', 'rango_años_escolaridad',
            'fuerza_trabajo', 'horas_trabajadas_semana', 'dias_trabajados_semana',
            'salario_mensual_nominal', 'moe_fuerza_trabajo', 'num_registros',
            'es_formal', 'es_informal', 'es_ocupado', 'es_desocupado',
            'es_joven', 'es_adulto', 'es_mayor', 'es_mujer', 'es_hombre'
        }
        
        # Seleccionar SOLO columnas que: (1) existen en DataFrame AND (2) están en whitelist
        valid_columns = [col for col in df.columns if col in tabla_columns_whitelist]
        
        # HARDCODED column order to ensure 'nan' doesn't sneak in
        column_order = [
            'year', 'quarter_str', 'quarter_num', 'mes', 'fecha_periodo',
            'municipio', 'entidad', 'sexo', 'rango_edad', 'nivel_instruccion',
            'clasificacion_poblacion', 'subclasificacion_poblacion', 
            'clasificacion_empleo', 'pea_clasificacion', 'situacion_empleo',
            'ocupacion', 'grupo', 'categoria', 'segundo_empleo', 'rango_años_escolaridad',
            'fuerza_trabajo', 'horas_trabajadas_semana', 'dias_trabajados_semana',
            'salario_mensual_nominal', 'moe_fuerza_trabajo', 'num_registros',
            'es_formal', 'es_informal', 'es_ocupado', 'es_desocupado',
            'es_joven', 'es_adulto', 'es_mayor', 'es_mujer', 'es_hombre'
        ]
        
        # Filtrar al orden exacto
        valid_columns = [col for col in column_order if col in df.columns]
        
        print(f"DEBUG: Valid columns (ordered) ({len(valid_columns)}): {valid_columns}")
        
        if not valid_columns:
            print(f"ERROR: No valid columns found! DataFrame has: {df.columns.tolist()}")
            raise ValueError("No valid columns found in DataFrame!")
        
        # Filtrar DataFrame a columnas válidas
        df_insert = df[valid_columns].copy()
        
        # Preparar insert
        columns = ', '.join([f'`{col}`' for col in df_insert.columns])
        placeholders = ', '.join(['%s'] * len(df_insert.columns))
        insert_sql = f"INSERT INTO `empleos_sonora` ({columns}) VALUES ({placeholders})"
        
        print(f"DEBUG: SQL statement: {insert_sql}")
        sql_debug_path = Path.cwd() / 'insert_sql_debug.txt'
        with open(sql_debug_path, 'w', encoding='utf-8') as f:
            f.write(insert_sql)
        print(f"DEBUG: SQL saved to {sql_debug_path}")
        
        logger.info(f"  Inserting columns: {valid_columns}")
        logger.info(f"  Total rows: {len(df_insert)}")
        
        # Insertar por lotes
        batch_size = 1000
        for i in range(0, len(df_insert), batch_size):
            batch = df_insert.iloc[i:i+batch_size].copy()
            
            values = []
            for row in batch.values:
                # Procesar cada fila: reemplazar NaN, None, 'nan' con None
                cleaned_row = []
                for val in row:
                    if pd.isna(val) or val is None:
                        cleaned_row.append(None)
                    elif isinstance(val, str) and val.strip().lower() in ['nan', 'none', '<na>', 'n/a']:
                        cleaned_row.append(None)
                    else:
                        cleaned_row.append(val)
                values.append(tuple(cleaned_row))
            
            # Log primeros valores para debug
            if i == 0:
                print(f"DEBUG: First row values: {values[0] if values else 'No values'}")
            
            cursor.executemany(insert_sql, values)
            
            if (i + batch_size) % 5000 == 0:
                logger.info(f"  - {min(i + batch_size, len(df_insert))} / {len(df_insert)} rows inserted")
        
        conn.commit()
        logger.info(f"✓ Total: {len(df_insert)} registros insertados en MySQL")
        
        cursor.close()
        conn.close()
        
    except Error as e:
        logger.error(f"✗ Error al insertar datos: {e}")
        raise

def main():
    """Ejecuta el flujo ETL completo"""
    logger.info("="*60)
    logger.info("INICIO ETL - EMPLEO INFORMAL EN SONORA (2015-2025)")
    logger.info("="*60)
    
    try:
        # 1. Extraer
        data = extraer_datos_api()
        
        # 2. Procesar
        df = procesar_datos(data)
        
        # 3. Crear indicadores
        df = crear_indicadores(df)
        
        # 4. Guardar CSV muestra y estadísticas
        df = guardar_datos_procesados(df)
        
        # 5. Crear BD MySQL
        crear_bd_mysql()
        
        # 6. Crear tabla
        crear_tabla_mysql(df)
        
        # 7. Insertar datos (SIEMPRE - datos principales en SQL)
        try:
            insertar_datos_mysql(df)
            logger.info("✓ Datos cargados exitosamente en MySQL")
        except Error as e:
            logger.error(f"✗ Error al insertar en MySQL: {e}")
            logger.warning("⚠️  Los datos se guardaron en CSV pero NO en MySQL.")
            logger.warning("   Verifica la conexión MySQL e intenta manualmente.")
            raise
        
        logger.info("="*60)
        logger.info("✓ ETL COMPLETADO EXITOSAMENTE")
        logger.info("="*60)
        logger.info(f"Resumen:")
        logger.info(f"  - Registros procesados: {len(df)}")
        logger.info(f"  - Período: {df['year'].min():.0f} - {df['year'].max():.0f}")
        logger.info(f"  - Municipios: {df['municipio'].nunique()}")
        logger.info(f"  - CSV muestra: {PROCESSED_DATA_DIR}")
        logger.info(f"  - BD SQL: {DB_CONFIG['database']}.empleos_sonora ({len(df)} registros)")
        
    except Exception as e:
        logger.error(f"✗ Error crítico en ETL: {e}")
        raise

if __name__ == "__main__":
    main()
