from flask import Flask, jsonify, request
import os

from main import run_detector

app = Flask(__name__)


@app.route("/")
def home():
    return {
        "message": "Dead Code Detector API",
        "usage": "/scan?path=your_project_path"
    }


@app.route("/scan")
def scan():
    path = request.args.get("path")

    if not path:
        return jsonify({"error": "Path parameter is required"}), 400

    if not os.path.exists(path):
        return jsonify({"error": "Provided path does not exist"}), 400

    result = run_detector(path)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
