#!/usr/bin/env python3   Para borrar la tabla empleos_sonora si existe y ejecutarla de nuevo
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME', 'empleos')
}

try:
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    
    # Limpiar tabla
    cursor.execute("DROP TABLE IF EXISTS empleos_sonora")
    conn.commit()
    print("✓ Tabla empleos_sonora eliminada")
    
    # Mostrar tablas restantes  
    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()
    print(f"✓ Tablas en la BD: {tables}")
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"✗ Error: {e}")
    raise
