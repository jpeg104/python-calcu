from flask import Flask, request, jsonify, render_template_string
from calculadora import sumar, restar, multiplicar, dividir

app = Flask(__name__)

OPERACIONES = {
    "sumar": sumar,
    "restar": restar,
    "multiplicar": multiplicar,
    "dividir": dividir,
}

ICONOS = {
    "sumar": "➕",
    "restar": "➖",
    "multiplicar": "✖️",
    "dividir": "➗",
}

BASE_HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ titulo }} - Calculadora</title>
    <meta name="description" content="Calculadora web con operaciones aritméticas básicas">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Inter', system-ui, sans-serif;
            background: linear-gradient(135deg, #0f172a 0%%, #1e1b4b 50%%, #0f172a 100%%);
            color: #e2e8f0;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }
        nav {
            background: rgba(15, 23, 42, 0.8);
            backdrop-filter: blur(12px);
            padding: 1rem 2rem;
            display: flex;
            gap: 1.5rem;
            align-items: center;
            border-bottom: 1px solid rgba(99, 102, 241, 0.2);
            position: sticky;
            top: 0;
            z-index: 10;
        }
        nav a {
            color: #94a3b8;
            text-decoration: none;
            font-weight: 500;
            font-size: 0.9rem;
            transition: all .3s ease;
            padding: 0.4rem 0.8rem;
            border-radius: 6px;
        }
        nav a:hover { color: #a78bfa; background: rgba(167, 139, 250, 0.1); }
        nav .brand {
            color: #f1f5f9;
            font-weight: 700;
            font-size: 1.25rem;
            margin-right: auto;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        nav .brand span { font-size: 1.4rem; }
        .container {
            max-width: 480px;
            width: 100%%;
            margin: 3rem auto;
            padding: 2.5rem;
            background: rgba(30, 41, 59, 0.6);
            backdrop-filter: blur(16px);
            border-radius: 20px;
            border: 1px solid rgba(99, 102, 241, 0.15);
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.4), 0 0 80px rgba(99, 102, 241, 0.05);
            animation: fadeIn 0.5s ease-out;
        }
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        h1 {
            font-size: 1.6rem;
            margin-bottom: 1.8rem;
            color: #f1f5f9;
            display: flex;
            align-items: center;
            gap: 0.6rem;
        }
        h1 .icon { font-size: 1.8rem; }
        label {
            display: block;
            margin-bottom: .4rem;
            font-size: .85rem;
            color: #94a3b8;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }
        input, select {
            width: 100%%;
            padding: .75rem 1rem;
            margin-bottom: 1.2rem;
            border-radius: 10px;
            border: 1px solid rgba(99, 102, 241, 0.2);
            background: rgba(15, 23, 42, 0.6);
            color: #e2e8f0;
            font-size: 1rem;
            font-family: 'Inter', sans-serif;
            transition: all .3s ease;
            outline: none;
        }
        input:focus, select:focus {
            border-color: #818cf8;
            box-shadow: 0 0 0 3px rgba(129, 140, 248, 0.15);
        }
        input::placeholder { color: #475569; }
        button {
            width: 100%%;
            padding: .85rem;
            border: none;
            border-radius: 10px;
            background: linear-gradient(135deg, #6366f1, #8b5cf6);
            color: #fff;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all .3s ease;
            font-family: 'Inter', sans-serif;
            letter-spacing: 0.02em;
            margin-top: 0.5rem;
        }
        button:hover {
            background: linear-gradient(135deg, #4f46e5, #7c3aed);
            transform: translateY(-2px);
            box-shadow: 0 10px 25px rgba(99, 102, 241, 0.3);
        }
        button:active { transform: translateY(0); }
        .result {
            margin-top: 1.5rem;
            padding: 1.2rem;
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.1), rgba(139, 92, 246, 0.1));
            border-radius: 12px;
            font-size: 1.2rem;
            text-align: center;
            border: 1px solid rgba(99, 102, 241, 0.2);
        }
        .result strong { color: #a78bfa; font-size: 1.4rem; }
        .error {
            color: #f87171;
            background: rgba(248, 113, 113, 0.1);
            padding: 1rem;
            border-radius: 10px;
            border: 1px solid rgba(248, 113, 113, 0.2);
        }
        .back-link {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            color: #818cf8;
            text-decoration: none;
            font-weight: 500;
            margin-top: 1.2rem;
            transition: color .3s;
        }
        .back-link:hover { color: #a78bfa; }
        .home-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1rem;
            margin-top: 1rem;
        }
        .op-card {
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 0.5rem;
            padding: 1.5rem 1rem;
            background: rgba(15, 23, 42, 0.5);
            border: 1px solid rgba(99, 102, 241, 0.15);
            border-radius: 14px;
            text-decoration: none;
            color: #e2e8f0;
            transition: all .3s ease;
        }
        .op-card:hover {
            background: rgba(99, 102, 241, 0.1);
            border-color: rgba(99, 102, 241, 0.4);
            transform: translateY(-4px);
            box-shadow: 0 10px 30px rgba(99, 102, 241, 0.15);
        }
        .op-card .op-icon { font-size: 2rem; }
        .op-card .op-name { font-weight: 600; font-size: 0.95rem; }
        footer {
            margin-top: auto;
            padding: 2rem;
            color: #475569;
            font-size: .8rem;
            text-align: center;
        }
        textarea {
            width: 100%%;
            padding: .75rem 1rem;
            margin-bottom: 1.2rem;
            border-radius: 10px;
            border: 1px solid rgba(99, 102, 241, 0.2);
            background: rgba(15, 23, 42, 0.6);
            color: #e2e8f0;
            font-size: 1rem;
            font-family: 'Inter', sans-serif;
            resize: vertical;
            min-height: 100px;
            outline: none;
            transition: all .3s ease;
        }
        textarea:focus {
            border-color: #818cf8;
            box-shadow: 0 0 0 3px rgba(129, 140, 248, 0.15);
        }
    </style>
</head>
<body>
    <nav>
        <span class="brand"><span>🧮</span> Calculadora</span>
        <a href="/">Inicio</a>
        <a href="/sumar">Sumar</a>
        <a href="/restar">Restar</a>
        <a href="/multiplicar">Multiplicar</a>
        <a href="/dividir">Dividir</a>
        <a href="/contacto">Contacto</a>
    </nav>
    <div class="container">
        {{ contenido|safe }}
    </div>
    <footer>&copy; 2026 Calculadora — Proyecto CI/CD</footer>
</body>
</html>
"""


@app.route("/")
def index():
    contenido = """
    <h1><span class="icon">🧮</span> Calculadora Web</h1>
    <p style="color:#94a3b8; margin-bottom:1.5rem;">Selecciona una operación para comenzar</p>
    <div class="home-grid">
        <a href="/sumar" class="op-card">
            <span class="op-icon">➕</span>
            <span class="op-name">Sumar</span>
        </a>
        <a href="/restar" class="op-card">
            <span class="op-icon">➖</span>
            <span class="op-name">Restar</span>
        </a>
        <a href="/multiplicar" class="op-card">
            <span class="op-icon">✖️</span>
            <span class="op-name">Multiplicar</span>
        </a>
        <a href="/dividir" class="op-card">
            <span class="op-icon">➗</span>
            <span class="op-name">Dividir</span>
        </a>
    </div>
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
            contenido='<p class="error">⚠️ Parámetros inválidos.</p>',
        ), 400

    func = OPERACIONES.get(op)
    if not func:
        return render_template_string(
            BASE_HTML,
            titulo="Error",
            contenido=f'<p class="error">⚠️ Operación desconocida: {op}</p>',
        ), 400

    try:
        res = func(a, b)
    except ValueError as e:
        return render_template_string(
            BASE_HTML,
            titulo="Error",
            contenido=f'<p class="error">⚠️ {e}</p>',
        ), 400

    icono = ICONOS.get(op, "🔢")
    contenido = f"""
    <h1><span class="icon">✅</span> Resultado</h1>
    <div class="result">{a} {op} {b} = <strong>{res}</strong></div>
    <br><a href="/" class="back-link">← Volver al inicio</a>
    """
    return render_template_string(BASE_HTML, titulo="Resultado", contenido=contenido)


def _pagina_operacion(nombre):
    icono = ICONOS.get(nombre, "🔢")
    contenido = f"""
    <h1><span class="icon">{icono}</span> {nombre.capitalize()}</h1>
    <form method="get" action="/resultado" id="{nombre}-form">
        <input type="hidden" name="op" value="{nombre}">
        <label for="a">Primer número</label>
        <input type="number" step="any" name="a" id="a" placeholder="Ej: 10" required>
        <label for="b">Segundo número</label>
        <input type="number" step="any" name="b" id="b" placeholder="Ej: 5" required>
        <button type="submit">Calcular {nombre}</button>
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
    <h1><span class="icon">📩</span> Contacto</h1>
    <form method="post" action="/contacto" id="contact-form">
        <label for="nombre">Nombre</label>
        <input type="text" name="nombre" id="nombre" placeholder="Tu nombre" required>
        <label for="email">Email</label>
        <input type="email" name="email" id="email" placeholder="tu@email.com" required>
        <label for="mensaje">Mensaje</label>
        <textarea name="mensaje" id="mensaje" placeholder="Escribe tu mensaje..." required></textarea>
        <button type="submit">Enviar mensaje</button>
    </form>
    """
    return render_template_string(BASE_HTML, titulo="Contacto", contenido=contenido)


@app.route("/contacto", methods=["POST"])
def contacto_post():
    nombre = request.form.get("nombre", "")
    contenido = f"""
    <h1><span class="icon">✅</span> ¡Gracias, {nombre}!</h1>
    <p style="color:#94a3b8; margin-top:1rem;">Tu mensaje ha sido recibido correctamente.</p>
    <br><a href="/" class="back-link">← Volver al inicio</a>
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
