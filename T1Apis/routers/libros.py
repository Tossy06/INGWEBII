from flask import Blueprint, jsonify, redirect, request, url_for
from infrastructure.libros import libros_db

libros_bp = Blueprint("libros", __name__)

@libros_bp.route("/libros", methods=["GET"])
def listar_libros():
    return jsonify(list(libros_db.values()))

@libros_bp.route("/libros", methods=["POST"])
def crear_libro():
    # Obtebemos los valores del formulario
    titulo = request.form["titulo"]
    autor = request.form["autor"]

    # El nuevo id es el mayor id existente + 1 (0 si no hay libros aun)
    nuevo_id = max([libro["id"] for libro in libros_db.values()], default= 0) + 1

    # Creamos el objeto con los valores del formulario
    libro = {
        "id": nuevo_id,
        "titulo": titulo,
        "autor": autor
    }
    libros_db[nuevo_id] = libro

    return jsonify(libro), 201


@libros_bp.route("/libros/<int:libro_id>", methods=["GET"])
def obtener_libro(libro_id):
    libro = libros_db.get(libro_id)
    if not libro:
        return jsonify({"error": "Libro no encontrado"}), 404
    return jsonify(libro)
