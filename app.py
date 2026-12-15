
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
      <body>
        <h1>Harness CI/CD + GCP Working!</h1>
        <h2>Application deployed successfully</h2>
        <p>GitHub + Harness + Docker + GCP</p>
      </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
