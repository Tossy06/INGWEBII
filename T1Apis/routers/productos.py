from math import ceil
from flask import Blueprint, jsonify, request
from infrastructure.productos import productos_db

productos_bp = Blueprint("productos", __name__)

# Valores por defecto cuando el cliente no envia los parametros de paginacion
PAGE_POR_DEFECTO = 1
LIMIT_POR_DEFECTO = 10


@productos_bp.route("/productos", methods=["GET"])
def listar_productos():
    # page y limit llegan como texto en la query string, hay que convertirlos
    try:
        page = int(request.args.get("page", PAGE_POR_DEFECTO))
        limit = int(request.args.get("limit", LIMIT_POR_DEFECTO))
    except ValueError:
        return jsonify({"error": "Los parametros page y limit deben ser numeros enteros"}), 400

    if page < 1 or limit < 1:
        return jsonify({"error": "Los parametros page y limit deben ser mayores a cero"}), 400

    productos = list(productos_db.values())
    total = len(productos)

    # Cortamos la lista completa al rango que corresponde a la pagina pedida
    inicio = (page - 1) * limit
    items = productos[inicio:inicio + limit]

    return jsonify({
        "total": total,
        "page": page,
        "limit": limit,
        "total_paginas": ceil(total / limit),
        "items": items,
    })
