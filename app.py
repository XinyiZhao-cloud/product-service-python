from flask import Flask, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# Minimal products endpoint for the Vue store-front:
# fetch(`${productServiceUrl}/products`)
@app.get("/products")
def get_products():
    return jsonify([
        {"id": 1, "name": "Dog Food", "price": 19.99},
        {"id": 2, "name": "Cat Toy", "price": 7.49},
        {"id": 3, "name": "Bird Seed", "price": 5.25},
    ])

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
