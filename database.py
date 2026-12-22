import sqlite3

DB_NOMBRE = "cuantia.db"


def conectar():
    conexion = sqlite3.connect(DB_NOMBRE)
    conexion.execute("PRAGMA foreign_keys = ON")
    return conexion


def crear_tablas():
    conexion = conectar()
    conexion.executescript("""
    CREATE TABLE IF NOT EXISTS negocio (
        id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        tipo TEXT NOT NULL CHECK (tipo IN ('comida', 'ropa', 'artesanias'))
    );

    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        categoria TEXT,
        precio_venta REAL NOT NULL,
        costo REAL NOT NULL DEFAULT 0,
        cantidad INTEGER NOT NULL DEFAULT 0,
        stock_minimo INTEGER NOT NULL DEFAULT 3,
        activo INTEGER NOT NULL DEFAULT 1
    );

    CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        telefono TEXT
    );

    CREATE TABLE IF NOT EXISTS ventas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
        cliente_id INTEGER REFERENCES clientes(id),
        medio_pago TEXT NOT NULL CHECK (medio_pago IN ('efectivo', 'yappy', 'transferencia', 'tarjeta')),
        total REAL NOT NULL,
        es_fiado INTEGER NOT NULL DEFAULT 0
    );

    CREATE TABLE IF NOT EXISTS detalle_ventas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        venta_id INTEGER NOT NULL REFERENCES ventas(id),
        producto_id INTEGER NOT NULL REFERENCES productos(id),
        cantidad INTEGER NOT NULL,
        precio_unitario REAL NOT NULL,
        costo_unitario REAL NOT NULL
    );

    CREATE TABLE IF NOT EXISTS abonos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        venta_id INTEGER NOT NULL REFERENCES ventas(id),
        fecha TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
        monto REAL NOT NULL,
        medio_pago TEXT NOT NULL CHECK (medio_pago IN ('efectivo', 'yappy', 'transferencia', 'tarjeta'))
    );
    """)
    conexion.commit()
    conexion.close()


if __name__ == "__main__":
    crear_tablas()
    print("Base de datos de Cuantia creada.")