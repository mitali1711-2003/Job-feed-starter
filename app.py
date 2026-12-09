"""Flask HTTP endpoint: GET /jobs?city=Pune&q=analyst&fresher_only=true"""
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
_jobs = load()

@app.route("/jobs")
def jobs():
    city = request.args.get("city") or None
    q = request.args.get("q") or None
    fresher_only = request.args.get("fresher_only", "true").lower() != "false"
    result = search(_jobs, city=city, role_contains=q, fresher_only=fresher_only)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
