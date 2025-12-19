from flask import Flask, render_template, request
from core.adfgvx import encrypt, decrypt, generate_square

app = Flask(__name__)

square = generate_square()

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    text = ""
    key = ""

    if request.method == "POST":
        text = request.form.get("text", "")
        key = request.form.get("key", "")
        action = request.form.get("action")

        if action == "encrypt":
            result = encrypt(text, key, square)
        elif action == "decrypt":
            result = decrypt(text, key, square)

    return render_template("index.html", text=text, key=key, result=result)

if __name__ == "__main__":
    app.run(debug=True)
