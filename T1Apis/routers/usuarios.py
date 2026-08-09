import re
from flask import Blueprint, jsonify, request
from infrastructure.usuarios import usuarios_db

usuarios_bp = Blueprint("usuarios", __name__)

# Formato basico de email: texto@dominio.extension
PATRON_EMAIL = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")


@usuarios_bp.route("/usuarios", methods=["GET"])
def listar_usuarios():
    return jsonify(list(usuarios_db.values()))


@usuarios_bp.route("/usuarios", methods=["POST"])
def crear_usuario():
    # silent=True evita un 500 si el cuerpo no es JSON valido
    datos = request.get_json(silent=True) or {}
    nombre = datos.get("nombre")
    email = datos.get("email")

    # 400: la peticion esta mal formada por culpa del cliente
    if not nombre or not email:
        return jsonify({"error": "Los campos nombre y email son obligatorios"}), 400

    if not PATRON_EMAIL.match(email):
        return jsonify({"error": "El formato del email no es valido"}), 400

    nuevo_id = max(usuarios_db, default=0) + 1
    usuario = {"id": nuevo_id, "nombre": nombre, "email": email}
    usuarios_db[nuevo_id] = usuario

    return jsonify(usuario), 201


@usuarios_bp.route("/usuarios/<int:usuario_id>", methods=["GET"])
def obtener_usuario(usuario_id):
    usuario = usuarios_db.get(usuario_id)

    # 404: la peticion es correcta pero el recurso no existe
    if not usuario:
        return jsonify({"error": "Usuario no encontrado"}), 404

    return jsonify(usuario)
