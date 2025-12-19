from flask import Flask, render_template, request
from core.cipher import (
    substitute_encrypt,
    substitute_decrypt,
    generate_key
)

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    text = ""
    key = ""

    if request.method == "POST":
        text = request.form.get("text", "")
        key = request.form.get("key", "")
        action = request.form.get("action")

        if action == "generate":
            key = generate_key()
        elif action == "encrypt":
            result = substitute_encrypt(text, key)
        elif action == "decrypt":
            result = substitute_decrypt(text, key)

    return render_template("index.html", text=text, key=key, result=result)

if __name__ == "__main__":
    app.run(debug=True)
