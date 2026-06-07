from math import *
from random import randint
x = randint(10,12)

question_1 = "2*3-4"
#replacing 2 in question 1 with x
question_1 = question_1.replace("2",str(x))


question_2 = "1+(2*3)/4"
#replacing 1 in question 2 with x
question_2 = question_2.replace("1", str(x))

question_3 = "5*8%3"
#replacing 5 in question 2 with x
question_3 = question_3.replace("5", str(x))

pick_question = randint(1,3)
if(pick_question==1):
    quiz = question_1
elif pick_question == 2:
    quiz = question_2
else:
    quiz = question_3

print(f"Predict the value of following expression : {quiz}")

user = float(input("prease inter the value: "))
if user == eval(quiz):
    print("Right answer...")
else:
    print("Wrong answer")
    print(f"Correct Answer is : {eval(quiz)}")