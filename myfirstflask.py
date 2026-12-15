from flask import Flask, render_template

app = Flask(__name__)

@app.route("/") 
def helloworld():
    return "Hello, World! Krittaya"

@app.route("/aiprototype") 
def helloKKU():
    return """<h1>AI Prototype</h1> <h2>Department of Statistics, Khon Kaen University</h2>"""


@app.route("/KrittayaCV", strict_slashes=False)
def KrittayaCV():
    return render_template("KrittayaCV.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
