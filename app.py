from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Base de conocimiento del chatbot
respuestas = {

    "hola": [
        "Hola 😄 ¿Cómo estás?",
        "Hola, soy Mini-Ronaldo IA 🤖",
        "Hola 👋 ¿En qué puedo ayudarte?",
        "Hey 😎",
        "Hola Carlos 🚀"
    ],

    "como estas": [
        "Estoy funcionando perfectamente 🚀",
        "Muy bien 😄",
        "Todo correcto por aquí.",
        "Listo para ayudarte 🤖"
    ],

    "quien eres": [
        "Soy Mini-Ronaldo IA 🤖",
        "Soy un chatbot basado en inteligencia artificial.",
        "Soy un mini asistente virtual creado para conversar.",
        "Fui desarrollado usando Python y Flask 😎"
    ],

    "quien te creo": [
        "Fui creado por el ingeniero Carlos Miramac 🚀",
        "Mi creador es Carlos Miramac 😎",
        "El ingeniero Carlos Miramac fue quien me desarrolló."
    ],

    "quien fue tu creador": [
        "Mi creador fue el ingeniero Carlos Miramac 🚀",
        "Carlos Miramac desarrolló este proyecto de inteligencia artificial.",
        "Fui creado por Carlos Miramac usando Python y Flask 😄"
    ],

    "mini-ronaldo": [
        "Sí 😎 soy Mini-Ronaldo IA",
        "Mini-Ronaldo activo y funcionando 🚀",
        "Ese soy yo 🤖"
    ],

    "python": [
        "Python es muy usado en inteligencia artificial.",
        "Python es excelente para Machine Learning.",
        "Python es uno de los lenguajes más populares.",
        "Python fue el lenguaje usado para crear este proyecto 😄"
    ],

    "ia": [
        "La inteligencia artificial permite a las máquinas aprender.",
        "La IA está transformando el mundo 🚀",
        "Machine Learning es una rama de la IA."
    ],

    "universidad": [
        "La universidad puede ser difícil 😅",
        "Mucho ánimo con tus estudios 💪",
        "La ingeniería requiere mucha práctica 😎"
    ],

    "triste": [
        "Espero que todo mejore pronto 💙",
        "Ánimo 😄",
        "Todo estará bien."
    ],

    "feliz": [
        "Me alegra escuchar eso 😄",
        "Excelente 🚀",
        "Qué buena noticia 😎"
    ],

    "programacion": [
        "La programación permite crear software y aplicaciones.",
        "Programar requiere lógica y práctica 😄",
        "Python es uno de los mejores lenguajes para comenzar."
    ],

    "flask": [
        "Flask es un framework de Python para aplicaciones web.",
        "Flask fue usado para crear este Mini-Ronaldo 🚀",
        "Flask es ligero y muy fácil de usar."
    ],

    "machine learning": [
        "Machine Learning permite que las máquinas aprendan de datos.",
        "El aprendizaje automático es parte de la IA.",
        "Los modelos pueden entrenarse usando datasets oficiales."
    ],

    "chiste": [
        "¿Por qué los programadores aman el modo oscuro? Porque la luz atrae bugs 😂",
        "¿Cuál es el café favorito de los programadores? El Java ☕😂",
        "Un programador entra a un bar y pide 1 cerveza, luego 10, luego 11 😎"
    ],

    "adios": [
        "Hasta luego 👋",
        "Nos vemos 😄",
        "Cuídate mucho 🚀",
        "Fue un gusto ayudarte 🤖"
    ]
}

@app.route('/', methods=['GET', 'POST'])
def index():

    resultado = ""

    if request.method == 'POST':

        texto = request.form['texto'].lower()

        encontrado = False

        # Buscar coincidencias
        for palabra in respuestas:

            if palabra in texto:

                resultado = random.choice(respuestas[palabra])

                encontrado = True

                break

        # Respuestas por defecto
        if not encontrado:

            respuestas_default = [
                "Interesante 🤔",
                "Cuéntame más sobre eso.",
                "No tengo mucha información sobre eso todavía.",
                "Estoy aprendiendo nuevas cosas 😄",
                "Esa es una buena pregunta.",
                "Podrías explicarme un poco más.",
                "Aún sigo aprendiendo 🚀"
            ]

            resultado = random.choice(respuestas_default)

    return render_template('index.html', resultado=resultado)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
