from flask import Flask, render_template, request, jsonify
from debugger import debug_code
from database import create_table, save_history, get_history

app = Flask(__name__)

# Create database table
create_table()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/debug", methods=["POST"])
def debug():

    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid request."}), 400

    code = data.get("code", "")
    language = data.get("language", "Python")

    if not code.strip():
        return jsonify({"error": "Please enter your code."}), 400

    result = debug_code(code, language)

    # Save debugging history
    save_history(language, code, result)

    return jsonify({"result": result})


@app.route("/history", methods=["GET"])
def history():

    records = get_history()

    return jsonify({"history": records})


if __name__ == "__main__":
    app.run(debug=True)