from flask import Blueprint, request, jsonify
from .analyzer import analyze_text

routes = Blueprint("routes", __name__)

@routes.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    result = analyze_text(data.get("text", ""))
    return jsonify(result)



