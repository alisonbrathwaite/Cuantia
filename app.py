import pandas as pd
import streamlit as st

from database import conectar, crear_tablas

crear_tablas()

st.set_page_config(page_title="Cuantia", page_icon="💼")

st.title("Cuantia")
st.caption("Tu negocio, tus cuentas en orden")

st.header("Productos")

with st.form("nuevo_producto", clear_on_submit=True):
    nombre = st.text_input("Nombre del producto")
    categoria = st.text_input("Categoría")
    col1, col2 = st.columns(2)
    precio = col1.number_input("Precio de venta", min_value=0.0, step=0.5, format="%.2f")
    costo = col2.number_input("Costo", min_value=0.0, step=0.5, format="%.2f")
    col3, col4 = st.columns(2)
    cantidad = col3.number_input("Cantidad disponible", min_value=0, step=1)
    minimo = col4.number_input("Avisar cuando queden", min_value=0, step=1, value=3)
    guardar = st.form_submit_button("Guardar producto")

if guardar:
    if nombre.strip() == "":
        st.error("Escribe el nombre del producto.")
    else:
        conexion = conectar()
        conexion.execute(
            "INSERT INTO productos (nombre, categoria, precio_venta, costo, cantidad, stock_minimo) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (nombre.strip(), categoria.strip(), precio, costo, cantidad, minimo),
        )
        conexion.commit()
        conexion.close()
        st.success(f"Producto guardado: {nombre.strip()}")

conexion = conectar()
productos = pd.read_sql_query(
    "SELECT nombre AS Producto, categoria AS Categoría, precio_venta AS Precio, "
    "costo AS Costo, cantidad AS Disponible, stock_minimo AS Mínimo "
    "FROM productos WHERE activo = 1 ORDER BY nombre",
    conexion,
)
conexion.close()

if productos.empty:
    st.info("Todavía no has agregado productos.")
else:
    pocos = productos[productos["Disponible"] <= productos["Mínimo"]]
    if not pocos.empty:
        st.warning("Se están acabando: " + ", ".join(pocos["Producto"]))
    st.dataframe(productos, hide_index=True)