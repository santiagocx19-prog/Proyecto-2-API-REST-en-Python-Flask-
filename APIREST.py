from flask import Flask, request, jsonify

app = Flask(__name__)

usuarios = [
    {"id": 1, "nombre": "Santiago"},
    {"id": 2, "nombre": "Andrés"}
]

@app.get("/")
def home():
    return {"mensaje": "API funcionando"}

@app.get("/users")
def get_users():
    return jsonify(usuarios)

@app.post("/add")
def add_user():
    data = request.json
    nuevo = {
        "id": len(usuarios) + 1,
        "nombre": data["nombre"]
    }
    usuarios.append(nuevo)
    return jsonify(nuevo)

if __name__ == "__main__":
    app.run(debug=True)
