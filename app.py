# app.py
from flask import Flask, render_template, request

from config import Config
from services import fetch_remote_questions, load_local_questions

app = Flask(__name__)
app.config.from_object(Config)


@app.route("/", methods=["GET", "POST"])
def index():
    folder = app.config["DATA_FOLDER"]
    api_url = app.config["API_URL"]

    # 1. Gather Data
    local_data = load_local_questions(folder)
    remote_data = fetch_remote_questions(api_url)
    all_questions = local_data + remote_data

    selected_answers = None
    score_data = None  # To hold score info

    if request.method == "POST":
        selected_answers = {}
        correct_count = 0

        for q in all_questions:
            key = f"answer_{q.id}"
            if key in request.form:
                user_choice = int(request.form[key])
                selected_answers[q.id] = user_choice

                # Check if correct
                if user_choice == q.correct_answer_id:
                    correct_count += 1

        # Calculate Percentage
        total = len(all_questions)
        percent = int((correct_count / total) * 100) if total > 0 else 0

        # Determine Feedback and Color
        if percent >= 90:
            feedback = "Excellent!"
            color = "green"
        elif percent >= 75:
            feedback = "Good"
            color = "blue"
        elif percent >= 50:
            feedback = "Fair"
            color = "orange"
        else:
            feedback = "Fail"
            color = "red"

        score_data = {"percent": percent, "feedback": feedback, "color": color}

    return render_template(
        "quiz.html",
        questions=all_questions,
        selected=selected_answers,
        score=score_data,
    )  # Pass score to template


if __name__ == "__main__":
    app.run(debug=True)
