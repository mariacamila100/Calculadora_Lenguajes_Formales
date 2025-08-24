from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

# --- Conjuntos ---
@app.route("/operacion_conjuntos", methods=["POST"])
def operacion_conjuntos():
    data = request.get_json()
    A = set(data.get("conjuntoA", "").replace(" ", "").split(",")) if data.get("conjuntoA") else set()
    B = set(data.get("conjuntoB", "").replace(" ", "").split(",")) if data.get("conjuntoB") else set()
    op = data.get("operacion")
    resultado = ""

    if op == "pertenencia":
        resultado = "B ⊆ A" if B.issubset(A) else "B ⊄ A"
    elif op == "union":
        resultado = f"A ∪ B = {{{', '.join(sorted(A.union(B)))}}}"
    elif op == "interseccion":
        resultado = f"A ∩ B = {{{', '.join(sorted(A.intersection(B)))}}}"
    elif op == "complemento":
        resultado = f"A \\ B = {{{', '.join(sorted(A - B))}}}"
    elif op == "diferencia":
        resultado = f"A - B = {{{', '.join(sorted(A - B))}}}"
    elif op == "simetrica":
        resultado = f"A ∆ B = {{{', '.join(sorted(A.symmetric_difference(B)))}}}"
    else:
        resultado = "Operación no válida"

    return jsonify({"resultado": resultado})

# --- Cadenas ---
@app.route("/operacion_cadenas", methods=["POST"])
def operacion_cadenas():
    data = request.get_json()
    A = data.get("cadenaA", "")
    B = data.get("cadenaB", "")
    op = data.get("operacion")
    resultado = ""

    if op == "concatenacion":
        resultado = f" A·B = {A + B}"

    elif op == "potenciacion":
        if B.isdigit():
            resultado = f"A^{B} = {A * int(B)}"
        else:
            resultado = "La potencia debe ser un número entero"

    elif op == "reflexion":
        resultado = f"A = {A} → Aʳ = {A[::-1]}"

    else:
        resultado = "Operación no válida"

    return jsonify({"resultado": resultado})

# --- Lenguajes ---
@app.route("/operacion_lenguajes", methods=["POST"])
def operacion_lenguajes():
    data = request.get_json()

    # Convertir entradas en listas
    A = [s.strip() for s in data.get("lenguajeA", []) if s.strip()]
    B = [s.strip() for s in data.get("lenguajeB", []) if s.strip()]
    op = data.get("operacion")
    n = int(data.get("potencia", 1)) if str(data.get("potencia", "1")).isdigit() else 1

    resultado = ""

    # --- Concatenación ---
    if op == "concatenacion":
        res = []
        for a in A:
            for b in B:
                res.append(a + b)
        resultado = f"L1 = {{{', '.join(A)}}}, L2 = {{{', '.join(B)}}} → L1·L2 = {{{', '.join(res)}}}"

    # --- Potenciación ---
    elif op == "potenciacion":
        if n < 0:
            return jsonify({"resultado": "La potencia debe ser un entero ≥ 0"})
        if n == 0:
            res = [""]
        else:
            res = A[:]
            for _ in range(n - 1):
                nuevo = []
                for x in res:
                    for y in A:
                        nuevo.append(x + y)
                res = nuevo
        resultado = f"L = {{{', '.join(A)}}} → L^{n} = {{{', '.join(res)}}}"

    # --- Reflexión ---
    elif op == "reflexion":
        res = []
        for a in A:
            res.append(a[::-1])
        resultado = f"L = {{{', '.join(A)}}} → Lʳ = {{{', '.join(res)}}}"

    # --- Unión ---
    elif op == "union":
        res = []
        for x in A:
            if x not in res:
                res.append(x)
        for y in B:
            if y not in res:
                res.append(y)
        resultado = f"L1 ∪ L2 = {{{', '.join(res)}}}"

    # --- Intersección ---
    elif op == "interseccion":
        res = []
        for x in A:
            if x in B:
                res.append(x)
        resultado = f"L1 ∩ L2 = {{{', '.join(res)}}}"

    # --- Resta ---
    elif op == "resta":
        res = []
        for x in A:
            if x not in B:
                res.append(x)
        resultado = f"L1 - L2 = {{{', '.join(res)}}}"

    # --- Clausura de Kleene ---
    elif op == "kleene":
        res = [""]
        for i in range(1, 4):  # hasta longitud 3
            for palabra in res[:]:
                for simbolo in A:
                    nueva = palabra + simbolo
                    if len(nueva) == i:
                        res.append(nueva)
        resultado = f"L = {{{', '.join(A)}}} → L* = {{ε, {', '.join(res[1:6])}, ...}} = ⋃(i=0→∞) L^i"

    # --- Clausura Positiva ---
    elif op == "positiva":
        res = []
        for i in range(1, 4):  # hasta longitud 3
            for palabra in ([""] if i == 1 else res):
                for simbolo in A:
                    nueva = palabra + simbolo
                    if len(nueva) == i:
                        res.append(nueva)
        resultado = f"L = {{{', '.join(A)}}} → L+ = {{{', '.join(res[:5])}, ...}} = ⋃(i=1→∞) L^i"

    else:
        resultado = "Operación no válida"

    return jsonify({"resultado": resultado})


if __name__ == "__main__":
    app.run(debug=True)
