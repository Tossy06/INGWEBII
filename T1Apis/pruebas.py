from main import app

# Cliente de pruebas: ejecuta los dos ejercicios sin necesidad de levantar el servidor


def probar_paginacion(cliente):
    print("Ejercicio 1 - Paginacion de productos")

    # Distintas combinaciones de page y limit, incluyendo casos invalidos
    combinaciones = [
        {},
        {"page": 1, "limit": 5},
        {"page": 3, "limit": 5},
        {"page": 2, "limit": 10},
        {"page": 99, "limit": 10},
        {"page": 0, "limit": 5},
        {"page": "abc", "limit": 5},
    ]

    for parametros in combinaciones:
        respuesta = cliente.get("/productos", query_string=parametros)
        datos = respuesta.get_json()

        if respuesta.status_code == 200:
            ids = [producto["id"] for producto in datos["items"]]
            print(f"  {parametros} -> {respuesta.status_code} total={datos['total']} ids={ids}")
        else:
            print(f"  {parametros} -> {respuesta.status_code} {datos['error']}")


def probar_errores_usuarios(cliente):
    print("Ejercicio 2 - Errores 400 y 404 en usuarios")

    # 201: caso correcto
    respuesta = cliente.post("/usuarios", json={"nombre": "Ana", "email": "ana@correo.com"})
    print(f"  crear valido -> {respuesta.status_code} {respuesta.get_json()}")

    # 400: email con formato invalido
    respuesta = cliente.post("/usuarios", json={"nombre": "Luis", "email": "luis-correo"})
    print(f"  email invalido -> {respuesta.status_code} {respuesta.get_json()}")

    # 400: falta un campo obligatorio
    respuesta = cliente.post("/usuarios", json={"nombre": "Luis"})
    print(f"  falta email -> {respuesta.status_code} {respuesta.get_json()}")

    # 200: el usuario creado si existe
    respuesta = cliente.get("/usuarios/1")
    print(f"  usuario 1 -> {respuesta.status_code} {respuesta.get_json()}")

    # 404: el usuario no existe
    respuesta = cliente.get("/usuarios/99")
    print(f"  usuario 99 -> {respuesta.status_code} {respuesta.get_json()}")


if __name__ == "__main__":
    cliente = app.test_client()
    probar_paginacion(cliente)
    print()
    probar_errores_usuarios(cliente)
