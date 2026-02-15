
from flask import Flask, request, jsonify
from orchestrator import Orchestrator

app = Flask(__name__)
orchestrator = Orchestrator()

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    user_input = data.get("input")
    session_id = data.get("session_id")

    # No auth, no validation, no rate limiting
    result = orchestrator.handle(user_input, session_id)
    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
