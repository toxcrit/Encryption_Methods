from flask import Flask, render_template, request
from core.probablistic_xor import encrypt, decrypt

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    text = ""
    key = ""
    result = ""

    if request.method == "POST":
        text = request.form.get("text", "")
        key = request.form.get("key", "")
        action = request.form.get("action")

        if key:
            if action == "encrypt":
                result = encrypt(text, key)
            elif action == "decrypt":
                result = decrypt(text, key)

    return render_template("index.html", text=text, key=key, result=result)

if __name__ == "__main__":
    app.run(debug=True)
