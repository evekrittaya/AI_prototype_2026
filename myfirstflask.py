from flask import Flask, render_template, request
import json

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

@app.route('/receive_get', methods=['GET'])
def web_service_API_GET():
    msg = request.args.get('msg')
    name = request.args.get('name')
    print(f'the input message from GET is {msg} from {name}.')
    return f'{msg} from {name} received !'

@app.route('/receive_post',methods=['POST']) 
def web_service_API_POST():

    payload = request.data.decode("utf-8")
    inmessage = json.loads(payload) # ทำ json

    print(inmessage)
    
    
    json_data = json.dumps({'y': 'received!'}) # ส่งกลับไปว่าได้รับเเล้ววว
    return json_data

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
