from flask import Flask, jsonify
app = Flask(__name__)
@app.get("/")
def index():
    return jsonify(
	service="infrastructure-lab",
	version="1.0.0"
    )

@app.get("/health")
def health():
    return jsonify(status="ok"), 200
