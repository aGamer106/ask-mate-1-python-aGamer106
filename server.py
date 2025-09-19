from flask import Flask, render_template, redirect, request, url_for

import data_manager
import connection
import time
global user_questions
global user_answers

app = Flask(__name__)


@app.route('/')
@app.route("/list")
def list_of_questions():
    user_questions = connection.get_all_questions()
    user_questions = sorted(user_questions, key=lambda d: d['submission_time'])
    question_id = 1
    return render_template('index.html', user_questions=user_questions, question_id=question_id)


@app.route('/question')
def question():
    return redirect('/')


@app.route('/question/<question_id>')
def question_id(question_id):
    questions = data_manager.read_question()
    answers = data_manager.get_answers()
    answer_list = []
    # user_answers = data_manager.get_answers()
    # user_answers = [a for a in data_manager.get_answers() if int(a.get("question_id")) == question_id]
    # for i in data_manager.get_answers():
    #     return i[question_id]
    # print(answer)
    for answer in answers:
        if answer["question_id"] == question_id:
            answer_list.append(answer)
    for question in questions:
        if question["id"] == question_id:
            return render_template('question.html', user_questions=question, answers=answer_list)


@app.route('/add-question', methods=['GET', 'POST'])
def add_question():
    if request.method == 'POST':
        questions = data_manager.read_question()
        new_question = {
            "id": int(questions[-1]["id"]) + 1,
            "submission_time": connection.get_current_time(),
            "view_number": 0,
            "vote_number": 0,
            "title": request.form.get("question_title"),
            "message": request.form.get("question")
        }
        questions.append(new_question)
        data_manager.write_data_to_table(new_question)
        return redirect(url_for('list_of_questions'))
    return render_template('add_question.html')


@app.route('/question/<question_id>/new-answer', methods=["GET", 'POST'])
def add_new_answer(question_id):
    if request.method == 'POST':
        answers = data_manager.get_answers()
        new_answer = {
            "id": int(answers[-1]["id"]) + 1,
            "submission_time": connection.get_current_time(),
            "vote_number": 0,
            "question_id": question_id,
            "message": request.form.get("answer_title")
        }
        answers.append(new_answer)
        data_manager.write_answers_to_table(new_answer)

        return redirect(url_for("question_id", question_id=question_id))
    return render_template("new_answer.html", question_id=question_id)


if __name__ == "__main__":
    app.run(
        debug=True
    )
