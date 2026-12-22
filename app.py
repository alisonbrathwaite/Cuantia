import pandas as pd
import streamlit as st

from database import conectar, crear_tablas

crear_tablas()

st.set_page_config(page_title="Cuantia", page_icon="💼")

st.title("Cuantia")
st.caption("Tu negocio, tus cuentas en orden")

if "carrito" not in st.session_state:
    st.session_state.carrito = []


def cargar_productos():
    conexion = conectar()
    tabla = pd.read_sql_query(
        "SELECT id, nombre, categoria, precio_venta, costo, cantidad, stock_minimo "
        "FROM productos WHERE activo = 1 ORDER BY nombre",
        conexion,
    )
    conexion.close()
    return tabla


def registrar_venta(carrito, medio_pago):
    conexion = conectar()
    total = sum(item["precio"] * item["cantidad"] for item in carrito)
    cursor = conexion.execute(
        "INSERT INTO ventas (medio_pago, total) VALUES (?, ?)",
        (medio_pago, total),
    )
    venta_id = cursor.lastrowid
    for item in carrito:
        conexion.execute(
            "INSERT INTO detalle_ventas "
            "(venta_id, producto_id, cantidad, precio_unitario, costo_unitario) "
            "VALUES (?, ?, ?, ?, ?)",
            (venta_id, item["id"], item["cantidad"], item["precio"], item["costo"]),
        )
        conexion.execute(
            "UPDATE productos SET cantidad = cantidad - ? WHERE id = ?",
            (item["cantidad"], item["id"]),
        )
    conexion.commit()
    conexion.close()
    return total


tab_vender, tab_productos = st.tabs(["Vender", "Productos"])

with tab_vender:
    st.header("Registrar venta")

    if "mensaje" in st.session_state:
        st.success(st.session_state.pop("mensaje"))

    productos = cargar_productos()
    disponibles = productos[productos["cantidad"] > 0]

    if disponibles.empty:
        st.info("Agrega productos con inventario en la pestaña Productos.")
    else:
        opciones = {
            f"{fila.nombre} - ${fila.precio_venta:.2f}": fila
            for fila in disponibles.itertuples()
        }
        elegido = st.selectbox("Producto", list(opciones.keys()))
        fila = opciones[elegido]

        en_carrito = sum(
            item["cantidad"] for item in st.session_state.carrito if item["id"] == int(fila.id)
        )
        restante = int(fila.cantidad) - en_carrito

        if restante <= 0:
            st.warning("Ya agregaste todo el inventario de este producto a la venta.")
        else:
            cantidad = st.number_input(
                "Cantidad", min_value=1, max_value=restante, step=1, value=1
            )
            if st.button("Agregar a la venta"):
                st.session_state.carrito.append(
                    {
                        "id": int(fila.id),
                        "nombre": fila.nombre,
                        "cantidad": int(cantidad),
                        "precio": float(fila.precio_venta),
                        "costo": float(fila.costo),
                    }
                )
                st.rerun()

    if st.session_state.carrito:
        st.subheader("Venta en curso")
        carrito = pd.DataFrame(st.session_state.carrito)
        carrito["Subtotal"] = carrito["precio"] * carrito["cantidad"]
        st.dataframe(
            carrito[["nombre", "cantidad", "precio", "Subtotal"]],
            hide_index=True,
        )
        total = carrito["Subtotal"].sum()
        st.subheader(f"Total: ${total:.2f}")

        medio = st.radio(
            "Medio de pago",
            ["efectivo", "yappy", "transferencia", "tarjeta"],
            horizontal=True,
        )

        col1, col2 = st.columns(2)
        if col1.button("Cobrar", type="primary"):
            cobrado = registrar_venta(st.session_state.carrito, medio)
            st.session_state.carrito = []
            st.session_state.mensaje = f"Venta registrada por ${cobrado:.2f} en {medio}."
            st.rerun()
        if col2.button("Vaciar"):
            st.session_state.carrito = []
            st.rerun()

with tab_productos:
    st.header("Productos")

    with st.form("nuevo_producto", clear_on_submit=True):
        nombre = st.text_input("Nombre del producto")
        categoria = st.text_input("Categoría")
        col1, col2 = st.columns(2)
        precio = col1.number_input("Precio de venta", min_value=0.0, step=0.5, format="%.2f")
        costo = col2.number_input("Costo", min_value=0.0, step=0.5, format="%.2f")
        col3, col4 = st.columns(2)
        cantidad_nueva = col3.number_input("Cantidad disponible", min_value=0, step=1)
        minimo = col4.number_input("Avisar cuando queden", min_value=0, step=1, value=3)
        guardar = st.form_submit_button("Guardar producto")

    if guardar:
        if nombre.strip() == "":
            st.error("Escribe el nombre del producto.")
        else:
            conexion = conectar()
            conexion.execute(
                "INSERT INTO productos "
                "(nombre, categoria, precio_venta, costo, cantidad, stock_minimo) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (nombre.strip(), categoria.strip(), precio, costo, cantidad_nueva, minimo),
            )
            conexion.commit()
            conexion.close()
            st.success(f"Producto guardado: {nombre.strip()}")
            st.rerun()

    productos = cargar_productos()
    if productos.empty:
        st.info("Todavía no has agregado productos.")
    else:
        pocos = productos[productos["cantidad"] <= productos["stock_minimo"]]
        if not pocos.empty:
            st.warning("Se están acabando: " + ", ".join(pocos["nombre"]))
        st.dataframe(
            productos.rename(
                columns={
                    "nombre": "Producto",
                    "categoria": "Categoría",
                    "precio_venta": "Precio",
                    "costo": "Costo",
                    "cantidad": "Disponible",
                    "stock_minimo": "Mínimo",
                }
            ).drop(columns=["id"]),
            hide_index=True,
        )