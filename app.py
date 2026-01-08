import streamlit as st
import pandas as pd
import sqlite3

# --- CONFIGURACIÓN DE LA BASE DE DATOS ---
def init_db():
    # Esto crea un archivo llamado 'escuela.db' en tu carpeta
    conn = sqlite3.connect('escuela.db')
    c = conn.cursor()
    # Creamos la tabla si no existe
    c.execute('''
        CREATE TABLE IF NOT EXISTS estudiantes (
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            nombre TEXT,
            ficha INTEGER,
            correo TEXT
        )
    ''')
    conn.commit()
    conn.close()

def guardar_estudiante(nombre, ficha, correo):
    conn = sqlite3.connect('escuela.db')
    c = conn.cursor()
    c.execute('INSERT INTO estudiantes (nombre, ficha, correo) VALUES (?, ?, ?)', 
              (nombre, ficha, correo))
    conn.commit()
    conn.close()

def leer_datos():
    conn = sqlite3.connect('escuela.db')
    # Pandas puede leer SQL directamente ¡Es genial!
    df = pd.read_sql_query("SELECT * FROM estudiantes", conn)
    conn.close()
    return df

# Inicializamos la DB al arrancar la app
init_db()

# --- INTERFAZ GRÁFICA (FRONTEND) ---
st.set_page_config(page_title="Dashboard Estudiantes", layout="wide")
st.title("🎓 Sistema de Gestión de Aprendices")

menu = st.sidebar.selectbox("Menú", ["Registro", "Dashboard", "Ayuda"])

if menu == "Registro":
    st.subheader("Registro de Nuevo Estudiante")
    with st.form("form_registro", clear_on_submit=True):
        nombre = st.text_input("Nombre Completo")
        # Usamos step=1 para asegurar que sean enteros
        ficha = st.number_input("Código de Ficha", min_value=0, step=1, format="%d")
        correo = st.text_input("Correo Electrónico")
        
        submit = st.form_submit_button("Guardar Estudiante")
        
        if submit:
            if nombre and ficha and correo:
                guardar_estudiante(nombre, ficha, correo)
                st.success(f"¡Estudiante {nombre} guardado en la Base de Datos!")
            else:
                st.warning("Por favor diligencia todos los campos")

elif menu == "Dashboard":
    st.subheader("Base de Datos en Tiempo Real")
    
    # Leemos los datos reales
    df = leer_datos()
    
    if not df.empty:
        # Métricas rápidas
        col1, col2 = st.columns(2)
        col1.metric("Total Estudiantes", len(df))
        col2.metric("Último Ingreso", df['nombre'].iloc[-1])
        
        # Tabla de datos
        st.dataframe(df, use_container_width=True)
        
        # Un gráfico simple de conteo por ficha
        st.subheader("Estudiantes por Ficha")
        conteo_fichas = df['ficha'].value_counts()
        st.bar_chart(conteo_fichas)
    else:
        st.info("Aún no hay estudiantes registrados en la base de datos.")

else:
    st.info("Sistema creado por el Instructor Carlos Peñaranda en Linux Mint.")
