"""
Script de utilidad: Verificar estado de MySQL y datos
Úsalo para diagnosticar problemas de conexión y cargas
"""

import mysql.connector
from mysql.connector import Error
from pathlib import Path
from dotenv import load_dotenv
import os

# Cargar config
load_dotenv()
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),  # Set via .env file
    'database': os.getenv('DB_NAME', 'empleos')
}

def test_conexion():
    """Prueba conexión básica a MySQL"""
    print("\n" + "="*60)
    print("🧪 PRUEBA 1: Conexión MySQL")
    print("="*60)
    
    try:
        # Conectar sin especificar BD
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        cursor.fetchone()
        cursor.close()
        conn.close()
        
        print(" Conexión a MySQL: OK")
        return True
        
    except Error as e:
        print(f" Error de conexión: {e}")
        print("\nAcciones:")
        print("1. Verifica que MySQL está corriendo:")
        print("   - Windows: net start MySQL80")

        print("2. Verifica credenciales en .env")
        return False

def test_database():
    """Prueba existencia de BD"""
    print("\n" + "="*60)
    print(" PRUEBA 2: Base de Datos")
    print("="*60)
    
    try:
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = conn.cursor()
        
        # Listar BDs
        cursor.execute("SHOW DATABASES")
        dbs = [db[0] for db in cursor.fetchall()]
        
        if DB_CONFIG['database'] in dbs:
            print(f" BD '{DB_CONFIG['database']}' existe")
        else:
            print(f"  BD '{DB_CONFIG['database']}' NO existe")
            print(f"   BDs disponibles: {', '.join(dbs)}")
        
        cursor.close()
        conn.close()
        return DB_CONFIG['database'] in dbs
        
    except Error as e:
        print(f"❌ Error: {e}")
        return False

def test_tabla():
    """Prueba existencia y contenido de tabla"""
    print("\n" + "="*60)
    print("🧪 PRUEBA 3: Tabla empleos_sonora")
    print("="*60)
    
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Verificar tabla existe
        cursor.execute("""
            SELECT TABLE_NAME FROM information_schema.TABLES 
            WHERE TABLE_SCHEMA = %s AND TABLE_NAME = 'empleos_sonora'
        """, (DB_CONFIG['database'],))
        
        if cursor.fetchone():
            print("✅ Tabla 'empleos_sonora' existe")
            
            # Contar registros
            cursor.execute("SELECT COUNT(*) FROM empleos_sonora")
            count = cursor.fetchone()[0]
            print(f"   Registros: {count:,}")
            
            if count > 0:
                # Períodos
                cursor.execute("SELECT MIN(year), MAX(year) FROM empleos_sonora")
                year_min, year_max = cursor.fetchone()
                print(f"   Período: {year_min:.0f} - {year_max:.0f}")
                
                # Municipios
                cursor.execute("SELECT COUNT(DISTINCT municipio) FROM empleos_sonora")
                mun_count = cursor.fetchone()[0]
                print(f"   Municipios: {mun_count}")
            else:
                print("    TABLA VACÍA")
        else:
            print(" Tabla 'empleos_sonora' NO existe")
        
        cursor.close()
        conn.close()
        
    except Error as e:
        print(f" Error: {e}")

def estadisticas():
    """Muestra estadísticas de datos"""
    print("\n" + "="*60)
    print("ESTADÍSTICAS DE DATOS")
    print("="*60)
    
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Tamaño BD
        cursor.execute("""
            SELECT ROUND(SUM(data_length + index_length) / 1024 / 1024, 2)
            FROM information_schema.TABLES
            WHERE TABLE_SCHEMA = %s
        """, (DB_CONFIG['database'],))
        size_mb = cursor.fetchone()[0]
        print(f"Tamaño BD: {size_mb} MB")
        
        # Última actualización
        cursor.execute("""
            SELECT MAX(UPDATE_TIME)
            FROM information_schema.TABLES
            WHERE TABLE_SCHEMA = %s
        """, (DB_CONFIG['database'],))
        update_time = cursor.fetchone()[0]
        print(f"Última actualización: {update_time}")
        
        cursor.close()
        conn.close()
        
    except Error as e:
        print(f"Error: {e}")

def reset_tabla():
    """Resetea tabla (CUIDADO: Borra datos)"""
    print("\n" + "="*60)
    print("⚠️  RESET DE TABLA")
    print("="*60)
    
    respuesta = input("¿Deseas borrar todos los datos de empleos_sonora? (s/n): ")
    
    if respuesta.lower() == 's':
        try:
            conn = mysql.connector.connect(**DB_CONFIG)
            cursor = conn.cursor()
            
            cursor.execute("DELETE FROM empleos_sonora")
            conn.commit()
            
            cursor.execute("SELECT COUNT(*) FROM empleos_sonora")
            count = cursor.fetchone()[0]
            
            print(f"✅ Tabla limpiada. Registros: {count}")
            print("   Próximo paso: Ejecuta 01_etl_empleo_sonora.py")
            
            cursor.close()
            conn.close()
            
        except Error as e:
            print(f" Error: {e}")
    else:
        print("Operación cancelada")

def main():
    print("\n" + "="*60)
    print("🔍 DIAGNÓSTICO: MySQL y Datos")
    print("="*60)
    
    # Ejecutar pruebas
    if not test_conexion():
        print("\nNo se puede continuar sin conexión a MySQL")
        return
    
    test_database()
    test_tabla()
    estadisticas()
    
    # Menú
    print("\n" + "="*60)
    print("📋 OPCIONES")
    print("="*60)
    print("1. Mostrar diagnóstico (ya hecho)")
    print("2. Reset de tabla (BORRAR DATOS)")
    print("3. Salir")
    
    opcion = input("\nOpción (1-3): ").strip()
    
    if opcion == '2':
        reset_tabla()
    
    print("\n✅ Diagnóstico completado\n")

if __name__ == "__main__":
    main()
