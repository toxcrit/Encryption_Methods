from flask import Flask, render_template, request
from core.sha256_hash import sha256_hash

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    text = ""
    result = ""

    if request.method == "POST":
        text = request.form.get("text", "").strip()
        if text:
            try:
                result = sha256_hash(text)
            except Exception as e:
                result = f"Произошла ошибка: {e}"

    return render_template("index.html", text=text, result=result)

if __name__ == "__main__":
    app.run(debug=True)
