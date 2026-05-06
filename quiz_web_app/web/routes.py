from db.query import get_all_quizzes, get_random_question
import random
from flask import redirect, url_for, session, request, render_template

def register_routes(app):

    @app.route("/")
    def home():
        quizzes = get_all_quizzes()
        return render_template("index.html", quizzes= quizzes)

        # html = "<h1>Quiz List</h1><ul>"

        # for q in quizzes:
        #     html += f"<li><a href='/start/{q['id']}'>{q['name']}</a></li>"

        # html += "</ul>"

        # return html
             
    @app.route("/start/<int:quiz_id>")
    def start_quiz(quiz_id):
        session["quiz_id"] = quiz_id
        session["used_questions"] = []
        session["score"] = 0
        return redirect(url_for("question"))
    
    @app.route("/question", methods=["GET", "POST"])
    def question():
        quiz_id = session.get("quiz_id")
        used_ids = session.get("used_questions", [])
        if not quiz_id:
            return "<h2>Belum pilih quiz. <a href='/'>Kembali</a></h2>"
        # ── POST: cek jawaban ──────────────────────────────
        if request.method == "POST":
            user_answer = request.form.get("answer")
            correct_answer = session.get("correct_answer")
            if user_answer == correct_answer:
                session["score"] += 1
                session["feedback"] = "✅ Correct!"

            else:
                session["feedback"] = f"❌ Wrong! Jawaban: {correct_answer}"
            return redirect(url_for("question"))
        # ── GET: ambil soal random ─────────────────────────
        q = get_random_question(quiz_id, used_ids)
        if not q:
            return redirect(url_for("result"))
        # Tandai soal ini sudah dipakai
        used_ids.append(q["id"])
        session["used_questions"] = used_ids # ← wajib re-assign ke session
        # Simpan jawaban benar (untuk dicek saat POST)
        session["correct_answer"] = q["answer"]
        # Acak urutan pilihan jawaban
        answers = [q["answer"], q["wrong1"], q["wrong2"], q["wrong3"]]
        random.shuffle(answers)
        feedback = session.pop("feedback", None)
        return render_template(
            "question.html",
            question=q,
            answers=answers, # ← list yang sudah diacak
            feedback=feedback
        )
      
    @app.route("/result")
    def result():
        score = session.get("score", 0)
        return render_template("result.html", score= score)

        # html = f"""
        # <h1>Quiz Selesai!</h1>
        # <h2>Skor kamu: {score}</h2>
        # <a href='/'>Main lagi</a>
        # """
        # return html