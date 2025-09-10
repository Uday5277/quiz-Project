from data import question_data
from question_model import Question
from quiz_brain import QuizBrain
question_bank = []
for dict in question_data:
   q_text = dict["text"]
   q_answer = dict['answer']
   q_text_bank = Question(q_text,q_answer)
   question_bank.append(q_text_bank)

quiz_questions = QuizBrain(question_bank)
while quiz_questions.still_has_questions():
   quiz_questions.next_question()

print("You have completed the quiz")
print(f"Your final score is {quiz_questions.score}/{quiz_questions.question_answer}")




