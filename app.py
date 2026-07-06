from flask import Flask, request, jsonify, render_template_string
from calculadora import sumar, restar, multiplicar, dividir

app = Flask(__name__)

OPERACIONES = {
    "sumar": sumar,
    "restar": restar,
    "multiplicar": multiplicar,
    "dividir": dividir,
}

BASE_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ titulo }} - Calculadora</title>
    <meta name="description" content="Calculadora web con operaciones aritméticas básicas">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: system-ui, sans-serif; background: #0f172a; color: #e2e8f0; min-height: 100vh; display: flex; flex-direction: column; align-items: center; }
        nav { width: 100%%; background: #1e293b; padding: 1rem 2rem; display: flex; gap: 1.5rem; align-items: center; border-bottom: 1px solid #334155; }
        nav a { color: #94a3b8; text-decoration: none; font-weight: 500; transition: color .2s; }
        nav a:hover, nav a.active { color: #38bdf8; }
        nav .brand { color: #f1f5f9; font-weight: 700; font-size: 1.2rem; margin-right: auto; }
        .container { max-width: 520px; width: 100%%; margin: 3rem auto; padding: 2rem; background: #1e293b; border-radius: 12px; border: 1px solid #334155; }
        h1 { font-size: 1.5rem; margin-bottom: 1.5rem; color: #f1f5f9; }
        label { display: block; margin-bottom: .3rem; font-size: .9rem; color: #94a3b8; }
        input, select { width: 100%%; padding: .6rem .8rem; margin-bottom: 1rem; border-radius: 8px; border: 1px solid #334155; background: #0f172a; color: #e2e8f0; font-size: 1rem; }
        button { width: 100%%; padding: .7rem; border: none; border-radius: 8px; background: #2563eb; color: #fff; font-size: 1rem; font-weight: 600; cursor: pointer; transition: background .2s; }
        button:hover { background: #1d4ed8; }
        .result { margin-top: 1rem; padding: 1rem; background: #0f172a; border-radius: 8px; font-size: 1.1rem; text-align: center; border: 1px solid #334155; }
        .error { color: #f87171; }
        footer { margin-top: auto; padding: 2rem; color: #475569; font-size: .85rem; }
    </style>
</head>
<body>
    <nav>
        <span class="brand">Calculadora</span>
        <a href="/">Inicio</a>
        <a href="/sumar">Sumar</a>
        <a href="/restar">Restar</a>
        <a href="/multiplicar">Multiplicar</a>
        <a href="/dividir">Dividir</a>
        <a href="/contacto">Contacto</a>
    </nav>
    <div class="container">
        {{ contenido }}
    </div>
    <footer>&copy; 2026 Calculadora - Proyecto DAST</footer>
</body>
</html>
"""


@app.route("/")
def index():
    contenido = """
    <h1>Calculadora Web</h1>
    <form method="get" action="/resultado" id="calc-form">
        <label for="a">Primer número</label>
        <input type="number" step="any" name="a" id="a" required>
        <label for="b">Segundo número</label>
        <input type="number" step="any" name="b" id="b" required>
        <label for="op">Operación</label>
        <select name="op" id="op">
            <option value="sumar">Sumar</option>
            <option value="restar">Restar</option>
            <option value="multiplicar">Multiplicar</option>
            <option value="dividir">Dividir</option>
        </select>
        <button type="submit">Calcular</button>
    </form>
    """
    return render_template_string(BASE_HTML, titulo="Inicio", contenido=contenido)


@app.route("/resultado")
def resultado():
    a = request.args.get("a", type=float)
    b = request.args.get("b", type=float)
    op = request.args.get("op", "sumar")

    if a is None or b is None:
        return render_template_string(
            BASE_HTML,
            titulo="Error",
            contenido='<p class="error">Parámetros inválidos.</p>',
        ), 400

    func = OPERACIONES.get(op)
    if not func:
        return render_template_string(
            BASE_HTML,
            titulo="Error",
            contenido=f'<p class="error">Operación desconocida: {op}</p>',
        ), 400

    try:
        res = func(a, b)
    except ValueError as e:
        return render_template_string(
            BASE_HTML,
            titulo="Error",
            contenido=f'<p class="error">{e}</p>',
        ), 400

    contenido = f"""
    <h1>Resultado</h1>
    <div class="result">{a} {op} {b} = <strong>{res}</strong></div>
    <br><a href="/" style="color:#38bdf8;">← Volver</a>
    """
    return render_template_string(BASE_HTML, titulo="Resultado", contenido=contenido)


def _pagina_operacion(nombre):
    contenido = f"""
    <h1>{nombre.capitalize()}</h1>
    <form method="get" action="/resultado" id="{nombre}-form">
        <input type="hidden" name="op" value="{nombre}">
        <label for="a">Primer número</label>
        <input type="number" step="any" name="a" id="a" required>
        <label for="b">Segundo número</label>
        <input type="number" step="any" name="b" id="b" required>
        <button type="submit">Calcular</button>
    </form>
    """
    return render_template_string(BASE_HTML, titulo=nombre.capitalize(), contenido=contenido)


@app.route("/sumar")
def pagina_sumar():
    return _pagina_operacion("sumar")


@app.route("/restar")
def pagina_restar():
    return _pagina_operacion("restar")


@app.route("/multiplicar")
def pagina_multiplicar():
    return _pagina_operacion("multiplicar")


@app.route("/dividir")
def pagina_dividir():
    return _pagina_operacion("dividir")


@app.route("/contacto")
def contacto():
    contenido = """
    <h1>Contacto</h1>
    <form method="post" action="/contacto" id="contact-form">
        <label for="nombre">Nombre</label>
        <input type="text" name="nombre" id="nombre" required>
        <label for="email">Email</label>
        <input type="email" name="email" id="email" required>
        <label for="mensaje">Mensaje</label>
        <input type="text" name="mensaje" id="mensaje" required>
        <button type="submit">Enviar</button>
    </form>
    """
    return render_template_string(BASE_HTML, titulo="Contacto", contenido=contenido)


@app.route("/contacto", methods=["POST"])
def contacto_post():
    nombre = request.form.get("nombre", "")
    contenido = f"""
    <h1>Gracias, {nombre}</h1>
    <p>Tu mensaje ha sido recibido.</p>
    <br><a href="/" style="color:#38bdf8;">← Volver</a>
    """
    return render_template_string(BASE_HTML, titulo="Gracias", contenido=contenido)


# --- API REST ---
@app.route("/api/<operacion>")
def api_operacion(operacion):
    func = OPERACIONES.get(operacion)
    if not func:
        return jsonify(error=f"Operación desconocida: {operacion}"), 400

    a = request.args.get("a", type=float)
    b = request.args.get("b", type=float)
    if a is None or b is None:
        return jsonify(error="Se requieren parámetros 'a' y 'b'"), 400

    try:
        resultado = func(a, b)
    except ValueError as e:
        return jsonify(error=str(e)), 400

    return jsonify(operacion=operacion, a=a, b=b, resultado=resultado)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
