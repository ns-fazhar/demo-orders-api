"""
Orders API — synthetic demo service for SRE Standards reporting.
"""
import logging
import signal
import sys
from flask import Flask, jsonify, request
import requests
from tenacity import retry, stop_after_attempt, wait_exponential

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

INVENTORY_URL = "https://inventory.example.com"
HTTP_TIMEOUT = 5

_shutting_down = False


def _handle_sigterm(signum, frame):
    global _shutting_down
    _shutting_down = True
    logger.info("SIGTERM received — draining")
    sys.exit(0)


signal.signal(signal.SIGTERM, _handle_sigterm)


@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
def _inventory_post(path, payload):
    return requests.post(f"{INVENTORY_URL}{path}", json=payload, timeout=HTTP_TIMEOUT)


@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
def _inventory_get(path):
    return requests.get(f"{INVENTORY_URL}{path}", timeout=HTTP_TIMEOUT)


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
    resp = _inventory_post("/reserve", data)
    return jsonify({"order_id": data.get("id"), "reserved": resp.json()}), resp.status_code


@app.route("/api/orders/<order_id>", methods=["GET"])
def get_order(order_id):
    resp = _inventory_get(f"/orders/{order_id}")
    return jsonify(resp.json()), resp.status_code


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(__import__("os").environ.get("PORT", "8080")))
