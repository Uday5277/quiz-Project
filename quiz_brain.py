class QuizBrain:
    def __init__(self,questions_list):
        self.questions_list = questions_list
        self.question_answer = 0
        self.score = 0


    def still_has_questions(self):
        return self.question_answer<len(self.questions_list)


    def next_question(self):
        current_question = self.questions_list[self.question_answer]
        self.question_answer+=1
        user_answer = input(f"Q.{self.question_answer}: {current_question.text} (True/False): ")
        self.check_answer(user_answer,current_question.answer)


    def check_answer(self,user_answer,correct_answer):
        if user_answer.lower() == correct_answer.lower():
            print("You got it right! ")
            self.score+=1
        else:
            print("That's wrong answer!")
        print(f"The correct answer is {correct_answer}")
        print(f"Your score is {self.score}/{self.question_answer}")
        print()



