import os
import requests
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder="../frontend", static_url_path="")
API_KEY = os.getenv("APIFOOTBALL_KEY", "")
API_BASE = "https://v3.football.api-sports.io"

@app.get("/")
def home():
    return send_from_directory(app.static_folder, "index.html")

@app.get("/api/status")
def status():
    return jsonify({
        "app": "Football ROI PRO",
        "api_key_configured": bool(API_KEY),
        "message": "API key is configured." if API_KEY else "Add APIFOOTBALL_KEY in server environment settings."
    })

@app.get("/api/fixtures")
def fixtures():
    if not API_KEY:
        return jsonify({"error": "API key is not configured on the server."}), 503
    date = request.args.get("date")
    if not date:
        return jsonify({"error": "Missing date parameter. Use YYYY-MM-DD."}), 400
    try:
        r = requests.get(
            f"{API_BASE}/fixtures",
            headers={"x-apisports-key": API_KEY},
            params={"date": date},
            timeout=20
        )
        r.raise_for_status()
        return jsonify(r.json())
    except requests.RequestException as exc:
        return jsonify({"error": "Football data provider request failed.", "details": str(exc)}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
