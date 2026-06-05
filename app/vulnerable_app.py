from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "SecureWatch Security Engine Sandbox"

if __name__ == "__main__":
    app.run(debug=True, port=5005)
