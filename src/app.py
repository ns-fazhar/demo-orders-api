"""
Orders API — synthetic demo service for SRE Standards reporting.
Intentionally contains a few reliability gaps for the demo.
"""
import logging
from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

INVENTORY_URL = "https://inventory.example.com"


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/metrics")
def metrics():
    return "# HELP orders_requests_total Total order requests\norders_requests_total 0\n", 200, {"Content-Type": "text/plain"}


@app.route("/api/orders", methods=["POST"])
def create_order():
    """Create an order — reserves stock in the inventory service."""
    data = request.get_json() or {}
    # Demo gap: external call without a timeout
    resp = requests.post(f"{INVENTORY_URL}/reserve", json=data)
    return jsonify({"order_id": data.get("id"), "reserved": resp.json()}), resp.status_code


@app.route("/api/orders/<order_id>", methods=["GET"])
def get_order(order_id):
    # Demo gap: external call without a timeout
    resp = requests.get(f"{INVENTORY_URL}/orders/{order_id}")
    return jsonify(resp.json()), resp.status_code


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(__import__("os").environ.get("PORT", "8080")))


@app.route("/api/orders/<order_id>/cancel", methods=["POST"])
def cancel_order(order_id):
    """Cancel an order (demo PR change — no test file added)."""
    # Demo gap: external call without a timeout
    resp = requests.post(f"{INVENTORY_URL}/orders/{order_id}/cancel")
    return jsonify(resp.json()), resp.status_code
