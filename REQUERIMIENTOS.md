# Cuantia: documento de requerimientos

## Problema
Muchos emprendedores pequeños venden comida, ropa o artesanías sin llevar una cuenta real. No saben cuánto vendieron, cuánto ganaron, qué les queda en inventario ni quién les debe.

## Usuario
Una persona que vende por su cuenta, que cobra de varias formas y que necesita registrar una venta en pocos segundos, muchas veces desde el celular y de pie.

## Requerimientos funcionales
- RF1. Al empezar, el usuario escoge su tipo de negocio, comida, ropa o artesanías, y la aplicación ajusta las categorías y los campos de sus productos.
- RF2. Crear, editar y desactivar productos con nombre, categoría, precio de venta, costo y cantidad disponible.
- RF3. Registrar una venta con uno o varios productos y su cantidad, y descontar el inventario automáticamente.
- RF4. Registrar el medio de pago de cada venta: efectivo, Yappy, transferencia o tarjeta.
- RF5. Marcar una venta como fiada a un cliente y registrar abonos hasta saldar la deuda.
- RF6. Mantener una lista de clientes con lo que cada uno debe.
- RF7. Mostrar el reporte del día y de la semana con total vendido, ganancia estimada y ventas por medio de pago.
- RF8. Alertar cuando un producto tenga poco inventario.
- RF9. Exportar los reportes a CSV.

## Requerimientos no funcionales
- RNF1. La interfaz debe ser usable en pantalla de celular y de computadora.
- RNF2. Registrar una venta no debe tomar más de cuatro o cinco toques.
- RNF3. Funcionar sin conexión a internet, con los datos guardados localmente.
- RNF4. Interfaz en español, con textos simples y sin vocabulario contable.
- RNF5. Los datos no se pierden al cerrar la aplicación.

## Fuera del alcance por ahora
Facturación electrónica oficial, cobros automáticos con Yappy o tarjeta, y varios usuarios con permisos distintos.