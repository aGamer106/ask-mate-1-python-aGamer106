import csv
import os

from flask import request

import connection

DATA_FILE_PATH = os.path.join(os.path.dirname(__file__), "question.csv")
ANSWERS_FILE_PATH = os.path.join(os.path.dirname(__file__), "answer.csv")
DATA_HEADER = ['id', 'submission_time', 'view_number', 'vote_number', 'title', 'message', 'image']
ANSWERS_HEADER = ["id", "submission_time", "vote_number", "question_id", "message", "image"]


def read_question():
    with open(DATA_FILE_PATH, 'rt') as csvfile:
        reader = csv.DictReader(csvfile, fieldnames=DATA_HEADER)
        reader = list(reader)
        return reader[1:]


def get_answers():
    answers = []
    with open(ANSWERS_FILE_PATH, 'rt') as csvfile:
        reader = csv.DictReader(csvfile, fieldnames=ANSWERS_HEADER)
        next(csvfile)
        for j in reader:
            answers.append(j)
    return answers


def get_question_by_id(id):
    with open(DATA_FILE_PATH, 'rt') as csvfile:
        reader = csv.DictReader(csvfile, fieldnames=DATA_HEADER)
        print(reader)
        next(csvfile)
        for i in reader:
            print(i.get('id'))


def get_answer_by_id(id):
    with open(ANSWERS_FILE_PATH, 'rt') as csvfile:
        reader = csv.DictReader(csvfile, fieldnames=ANSWERS_HEADER)
        print(reader)
        next(csvfile)
        for i in reader:
            print(i.get('id'))


def write_data_to_table(data):
    with open(DATA_FILE_PATH, 'a') as csvfile:
        question = csv.DictWriter(csvfile, fieldnames=DATA_HEADER)
        question.writerow(data)


def write_answers_to_table(data):
    with open(ANSWERS_FILE_PATH, 'a') as csvfile:
        answer = csv.DictWriter(csvfile, fieldnames=ANSWERS_HEADER)
        answer.writerow(data)


def send_data_to_table(title, message):
    with open(DATA_FILE_PATH, 'w', newline='') as csvfile:
        if request.method == 'POST':
            title = request.form.get('title')
            message = request.form.get('message')
    print(title, " ", message)


