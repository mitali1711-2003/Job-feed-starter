"""Flask app: GET / serves index.html, GET /jobs?city=Pune&q=analyst&fresher_only=true"""
import os

from flask import Flask, jsonify, request, send_from_directory
from jobfeed.feed import load, search

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)
_jobs = load()

@app.route("/")
def index():
    return send_from_directory(BASE_DIR, "index.html")

@app.route("/data/jobs.json")
def jobs_data():
    return send_from_directory(os.path.join(BASE_DIR, "data"), "jobs.json")

@app.route("/jobs")
def jobs():
    city = request.args.get("city") or None
    q = request.args.get("q") or None
    fresher_only = request.args.get("fresher_only", "true").lower() != "false"
    result = search(_jobs, city=city, role_contains=q, fresher_only=fresher_only)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
