from flask import Flask

app = Flask(__name__)

def nemeh(a, b):
    return a + b

@app.route("/")
def home():
    return "Сайн байна уу! DevOps-ийн анхны апп минь ажиллаж байна."

@app.route("/sum/<int:a>/<int:b>")
def sum_route(a, b):
    return str(nemeh(a, b))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)