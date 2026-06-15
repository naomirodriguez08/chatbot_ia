from flask import Flask, render_template, request, jsonify
from datetime import datetime
import requests

app = Flask(__name__)

def obtener_respuesta(mensaje):
    mensaje = mensaje.lower()

    if "quién eres" in mensaje or "como te llamas" in mensaje:
        return "Soy un chatbot desarrollado con Python y Flask. Mi función es ayudarte a resolver dudas."

    elif "servicios" in mensaje:
        return "Ofrecemos asesoría informática y desarrollo web."

    elif "ubicados" in mensaje or "dónde están" in mensaje:
        return "Nos encontramos en Tepic, Nayarit."

    elif "horario" in mensaje or "a qué hora abren" in mensaje:
        return "Nuestro horario es de lunes a viernes de 8:00 a.m. a 4:00 p.m."

    elif "qué hora es" in mensaje:
        hora = datetime.now().strftime("%H:%M")
        return f"La hora actual es {hora}."

    elif "qué día es hoy" in mensaje:
        fecha = datetime.now().strftime("%d/%m/%Y")
        return f"Hoy es {fecha}."

    elif "temperatura de tepic" in mensaje:
        return "La temperatura de Tepic es aproximadamente de 30°C."

    elif "gracias" in mensaje:
        return "¡Con gusto! Estoy para ayudarte."

    elif "adiós" in mensaje:
        return "Hasta luego. Que tengas un excelente día."

    else:
        return "Lo siento, no entiendo tu pregunta. Intenta formularla de otra manera."

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    mensaje = request.json["mensaje"]
    respuesta = obtener_respuesta(mensaje)

    return jsonify({
        "respuesta": respuesta
    })

if __name__ == "__main__":
    app.run(debug=True)