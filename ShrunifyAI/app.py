from datetime import datetime
from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import or_

db = SQLAlchemy()

FAQ_SEED = [
    ("admission", "How can I apply for admission?", "Visit the college admissions office or the official college website. Check the current admission notice for eligibility, documents and deadlines."),
    ("fees", "Where can I find fee details?", "For the latest fee structure, contact the accounts section. Fees can vary by course and academic year."),
    ("library", "What are the library timings?", "Please check the library notice board or contact the librarian for today's opening and closing times."),
    ("exam", "Where are examination notifications published?", "Examination schedules and notices are usually shared through the examination section and official student communication channels."),
    ("timetable", "How can I get my class timetable?", "Ask your department office or class coordinator for the latest timetable. Timetables may change during the semester."),
    ("placement", "How do I contact the placement cell?", "Contact your college placement and training cell for company drives, eligibility criteria and registration information."),
    ("hostel", "How can I get hostel information?", "Contact the hostel office for room availability, fees, rules and application procedures."),
    ("attendance", "Where can I check attendance?", "Check your institution's student portal or ask your class coordinator. Attendance records are maintained by the department."),
    ("documents", "Which documents are needed for admission?", "Commonly requested documents include previous academic marks cards, transfer certificate, identity proof and photographs. Confirm the exact list with admissions."),
    ("contact", "How do I contact the college office?", "Visit the main office during working hours or use the contact details published on your institution's official website.")
]

def create_app(test_config=None):
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY="replace-this-before-deployment",
        SQLALCHEMY_DATABASE_URI="sqlite:///shrunify.db",
        SQLALCHEMY_TRACK_MODIFICATIONS=False
    )
    if test_config:
        app.config.update(test_config)
    db.init_app(app)

    class FAQ(db.Model):
        id = db.Column(db.Integer, primary_key=True)
        category = db.Column(db.String(80), nullable=False)
        question = db.Column(db.String(250), nullable=False)
        answer = db.Column(db.Text, nullable=False)

    class ChatLog(db.Model):
        id = db.Column(db.Integer, primary_key=True)
        user_message = db.Column(db.Text, nullable=False)
        bot_reply = db.Column(db.Text, nullable=False)
        created_at = db.Column(db.DateTime, default=datetime.utcnow)

    app.FAQ = FAQ
    app.ChatLog = ChatLog

    with app.app_context():
        db.create_all()
        if FAQ.query.count() == 0:
            for category, question, answer in FAQ_SEED:
                db.session.add(FAQ(category=category, question=question, answer=answer))
            db.session.commit()

    def find_answer(message):
        words = set(message.lower().replace("?", " ").replace(".", " ").split())
        # Simple transparent keyword matching: no AI service or external API.
        matches = []
        for faq in FAQ.query.all():
            searchable = set((faq.category + " " + faq.question + " " + faq.answer).lower().split())
            score = len(words & searchable)
            if score:
                matches.append((score, faq))
        if matches:
            matches.sort(key=lambda item: item[0], reverse=True)
            return matches[0][1].answer
        return ("I couldn't find a reliable answer in the campus knowledge base. "
                "Please contact your department office or ask the relevant college staff. "
                "You can also try keywords such as admissions, fees, exams, timetable, library or placements.")

    @app.route("/")
    def home():
        total_faqs = FAQ.query.count()
        total_chats = ChatLog.query.count()
        return render_template("index.html", total_faqs=total_faqs, total_chats=total_chats)

    @app.route("/api/chat", methods=["POST"])
    def chat():
        data = request.get_json(silent=True) or {}
        message = (data.get("message") or "").strip()
        if not message:
            return jsonify({"error": "Please enter a question."}), 400
        if len(message) > 1000:
            return jsonify({"error": "Please keep your question under 1000 characters."}), 400
        reply = find_answer(message)
        db.session.add(ChatLog(user_message=message, bot_reply=reply))
        db.session.commit()
        return jsonify({"reply": reply})

    @app.route("/api/faqs")
    def faqs():
        items = FAQ.query.order_by(FAQ.category).all()
        return jsonify([{"id": f.id, "category": f.category, "question": f.question, "answer": f.answer} for f in items])

    @app.route("/admin")
    def admin():
        items = FAQ.query.order_by(FAQ.category).all()
        recent = ChatLog.query.order_by(ChatLog.created_at.desc()).limit(8).all()
        return render_template("admin.html", faqs=items, recent=recent, total_chats=ChatLog.query.count())

    @app.post("/admin/faq")
    def add_faq():
        category = request.form.get("category", "").strip()
        question = request.form.get("question", "").strip()
        answer = request.form.get("answer", "").strip()
        if category and question and answer:
            db.session.add(FAQ(category=category, question=question, answer=answer))
            db.session.commit()
        return __import__("flask").redirect("/admin")

    @app.post("/admin/faq/<int:faq_id>/delete")
    def delete_faq(faq_id):
        item = db.session.get(FAQ, faq_id)
        if item:
            db.session.delete(item)
            db.session.commit()
        return __import__("flask").redirect("/admin")

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
