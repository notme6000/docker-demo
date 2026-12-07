from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <body style="background:#121212;color:white;
                     text-align:center;padding:100px;">
            <h1>DevOps CI/CD Demonstration</h1>
            <h2>Application Version 1.0</h2>
            <p>Running inside a Docker container</p>
        </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
