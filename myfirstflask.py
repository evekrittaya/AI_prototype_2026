from flask import Flask, render_template, request, jsonify
from datetime import datetime
from pathlib import Path
from threading import Lock
import csv

app = Flask(__name__)

# ตำแหน่งไฟล์เก็บข้อความ
CSV_FILE = Path(__file__).resolve().parent / "messages.csv"

# ชื่อคอลัมน์ในไฟล์ CSV
FIELDS = ["time", "name", "msg", "method"]

file_lock = Lock()


# ฟังก์ชันบันทึกข้อความ
def save_message(name, msg, method):

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with file_lock:

        new_file = (
            not CSV_FILE.exists()
            or CSV_FILE.stat().st_size == 0
        )

        with CSV_FILE.open(
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(file, fieldnames=FIELDS)

            if new_file:
                writer.writeheader()

            writer.writerow({
                "time": current_time,
                "name": name,
                "msg": msg,
                "method": method
            })


# ฟังก์ชันอ่านข้อความจาก CSV
def load_messages():

    with file_lock:

        if not CSV_FILE.exists():
            return []

        with CSV_FILE.open(
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)
            messages = list(reader)

    # เรียงข้อความล่าสุดขึ้นก่อน
    return messages[::-1]


# ตรวจสอบข้อมูลและบันทึกข้อความ
def receive_message(data, method):

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid data"}), 400

    name = data.get("name")
    msg = data.get("msg", data.get("message"))

    if not isinstance(name, str) or not isinstance(msg, str):
        return jsonify({
            "error": "Please provide name and msg"
        }), 400

    name = name.strip()
    msg = msg.strip()

    if not name or not msg:
        return jsonify({
            "error": "Name and message cannot be empty"
        }), 400

    if len(name) > 100 or len(msg) > 1000:
        return jsonify({"error": "Message too long"}), 400

    save_message(name, msg, method)

    print(f"Received {method}: {msg} from {name}")

    return jsonify({
        "y": "received!",
        "name": name,
        "msg": msg,
        "method": method
    })


# หน้าแรกเดิม
@app.route("/")
def helloworld():
    return "Hello, World! Krittaya"


# หน้า AI Prototype เดิม
@app.route("/aiprototype")
def helloKKU():
    return """
    <h1>AI Prototype</h1>
    <h2>Department of Statistics, Khon Kaen University</h2>
    """


# หน้าเว็บไซต์ CV
@app.route("/KrittayaCV", strict_slashes=False)
def KrittayaCV():

    messages = load_messages()

    return render_template(
        "KrittayaCV.html",
        messages=messages
    )


# รับข้อความแบบ GET
@app.route("/receive_get", methods=["GET"])
def web_service_API_GET():

    data = request.args.to_dict()

    return receive_message(data, "GET")


# รับข้อความแบบ POST
@app.route("/receive_post", methods=["POST"])
def web_service_API_POST():

    data = request.get_json(silent=True, force=True)

    if data is None:
        data = request.form.to_dict()

    return receive_message(data, "POST")


# เปิด Flask Server
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)