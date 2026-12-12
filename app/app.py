from flask import Flask, request, jsonify
from app.question_bank import get_questions

app = Flask(__name__)

@app.route("/")
def home():
    return "AI Interview Simulator Running Successfully!"

@app.route("/questions")
def questions():

    domain = request.args.get("domain")
    topic = request.args.get("topic")
    difficulty = request.args.get("difficulty")

    if not domain or not topic or not difficulty:
        return jsonify({
            "error": "Please provide domain, topic, and difficulty."
        }), 400

    filtered_questions = get_questions(
        domain,
        topic,
        difficulty
    )

    if filtered_questions.empty:
        return jsonify({
            "message": "No matching questions found."
        }), 404

    return jsonify(
        filtered_questions.to_dict(orient="records")
    )

if __name__ == "__main__":
    app.run(debug=True)