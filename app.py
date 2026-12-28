from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "<h1>Hello, Docker! 🚀</h1><p>这是一个由 Flask 与 Docker 驱动的网页</p >"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)