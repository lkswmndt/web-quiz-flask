from db.connection import get_connection
from db.schema import create_tables
from scripts.seed import seed_questions, seed_quiz, seed_quiz_content
from db.query import get_questions_by_quiz_and_type, get_random_question
from web.app import create_app

def main():
    conn = get_connection()
    print("Database connected:", conn)
    conn.close()
    create_tables()
    print('Tables Created')
    seed_questions()
    seed_quiz()
    seed_quiz_content()
    print('Data seeded')
    #questions = get_questions_by_quiz_and_type(1, "easy")

    # for q in questions:
    #     print(dict(q))
    current_id = 0

    # while True:
    #     q = get_next_question(current_id, 1)

    #     if not q:
    #         print("Quiz selesai!")
    #         break

    #     current_id = q["id"]

    #     print("\nSoal:", q["question"])
    #     print("A.", q["answer"])
    #     print("B.", q["wrong1"])
    #     print("C.", q["wrong2"])
    #     print("D.", q["wrong3"])

    #     input("Enter untuk lanjut...")

app = create_app() 
if __name__ == "__main__":
    # main()
    app.run(debug=True)