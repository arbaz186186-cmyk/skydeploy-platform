from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to SKYDEPLOY",
        "status": "Application is running"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "SKYDEPLOY"
    }), 200


@app.route("/api/info")
def info():
    return jsonify({
        "application": "SKYDEPLOY",
        "version": "1.0.0",
        "environment": "development"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
