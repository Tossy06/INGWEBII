# Datos de ejemplo para poder probar la paginacion sin crear productos a mano
productos_db = {
    producto_id: {
        "id": producto_id,
        "nombre": f"Producto {producto_id}",
        "precio": producto_id * 1000,
    }
    for producto_id in range(1, 26)
}
