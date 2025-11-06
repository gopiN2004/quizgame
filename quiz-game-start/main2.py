from data2 import question_data
from question_model2 import Question
from quiz_brain2 import Quizbrain

question_bank=[]
for question in question_data:
    question_text=question["question"]
    question_answer=question["correct_answer"]
    new_question=Question(question_text,question_answer)
    question_bank.append(new_question)

quiz=Quizbrain(question_bank)
while quiz.still_has_question:

 quiz.next_question()
print("your quiz has bee ended ")
print(f"your finall score is an {quiz.score}/{quiz.question_number}")