from flask import Flask, request, jsonify

app = Flask(__name__)

# Ruta GET /info
@app.route('/info', methods=['GET'])
def info():
    return jsonify({
        "app": "StudyPlanner API",
        "version": "1.0",
        "descripcion": "API creada con Flask para el proyecto Capstone"
    })

# Ruta POST /mensaje
@app.route('/mensaje', methods=['POST'])
def mensaje():
    data = request.get_json()

    nombre = data.get("nombre")
    mensaje = data.get("mensaje")

    respuesta = {
        "respuesta": f"Hola {nombre}, recibimos tu mensaje: {mensaje}"
    }

    return jsonify(respuesta)

if __name__ == '__main__':
    app.run(debug=True)