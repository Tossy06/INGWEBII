from flask import Flask, render_template
from infrastructure.libros import libros_db
from routers.libros import libros_bp
from routers.productos import productos_bp
from routers.usuarios import usuarios_bp

# Demo: diseno de una API REST siguiendo convenciones (sustantivos en plural, verbos HTTP,
# codigos de estado adecuados) equivalente a lo que documentaria una especificacion OpenAPI 3.0
app = Flask(__name__)

app.register_blueprint(libros_bp)
app.register_blueprint(productos_bp)
app.register_blueprint(usuarios_bp)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/crear")
def vista_crear_libro():
    return render_template("crear.html")


@app.route("/listar")
def vista_listar_libros():
    return render_template("listar.html", libros=list(libros_db.values()))


if __name__ == "__main__":
    app.run(port=5000, debug=True)