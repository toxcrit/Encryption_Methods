from flask import Flask, render_template, request
from core.rc4_two_key import rc4_two_key_encrypt, rc4_two_key_decrypt

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    text = ""
    key1 = ""
    key2 = ""
    result = ""

    if request.method == "POST":
        text = request.form.get("text", "")
        key1 = request.form.get("key1", "")
        key2 = request.form.get("key2", "")
        action = request.form.get("action")

        if key1 and key2 and text:
            try:
                if action == "encrypt":
                    result = rc4_two_key_encrypt(text, key1, key2)
                elif action == "decrypt":
                    result = rc4_two_key_decrypt(text, key1, key2)
            except Exception as e:
                result = f"Ошибка: {e}"

    return render_template("index.html", text=text, key1=key1, key2=key2, result=result)

if __name__ == "__main__":
    app.run(debug=True)
