from flask import Flask, render_template
from backend.preference.preference_model import PreferenceModel
from backend.quiz.quiz import Quiz, Question
from auth.auth_callback import auth_blueprint
from backend.api.playlist_routes import api_bp  # Import the new blueprint

app = Flask(__name__)

# Register blueprints
# Move object instantiation into playlist_routes also
app.register_blueprint(auth_blueprint)
app.register_blueprint(api_bp)  # Register API routes from Char's api file now called playlist_routes.py

# Quiz setup
pref_model = PreferenceModel()
quiz_questions = [
    # Questions are objects that just contain a string
    Question("You prefer songs that feel more natural and acoustic rather than electric and polished:"),
    Question("You prefer songs that make you want to move and dance:"),
    Question("You prefer softer, more gentle tracks over bold, high-energy ones:"),
    Question("You prefer dark and moody songs over bright and cheery ones:"),
    Question("You prefer slow and relaxing songs over fast, energetic ones:")
]
# Quiz object contains a lis of Question objects
quiz = Quiz(quiz_questions)

# "Splash" page of frontend
@app.route("/")
def home():
    return render_template("index.html")

# Quiz page of frontend (form.html)
# Other pages moved to playlist_routes.py
@app.route("/quiz")
def quiz_page():
    question_feature_pairs = list(zip(quiz.questions, pref_model.QUESTION_TO_FEATURE))
    return render_template(
        "form.html",
        question_feature_pairs=question_feature_pairs,
        options=list(pref_model.ANSWER_WEIGHTS.keys())
    )

# User
if __name__ == "__main__":
    app.run()
