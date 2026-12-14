# This is the quiz game
"This project halped me work on my logic skills and problem solving. This project also helped me work on my debugging skills and identifying bugs. I was able to learn new things in this project like using a list and the sys library. I think this project really helped my learning."
import random
import sys
number_of_question = int(input("How many questions?"))

        
score = 0

def make_question():
    number1= random.randint(0,20)
    number2= random.randint(0,20)
    operators= ["+","-","/","*"]
    operation = random.choice("+-/*")
    equation= "What is "+str(number1)+str(operation)+str(number2) +"?"
    return [equation,number1,number2,operation,operators]
    
def check_answers(operations,num1,num2,correct_answers):
    if operations == "+":
        if int(answer) == num1 + num2:
            print("Correct")
            correct_answers = correct_answers+1
        else:
            answerplus = num1+num2
            print("Wrong",str(num1),"+",str(num2),"=",str(answerplus))
    if operations == "-":
        if int(answer) == num1 - num2:
            print("Correct")
            correct_answers = correct_answers+1
        else:
            answerminus = num1 - num2
            print("Wrong",str(num1),"-",str(num2),"=",str(answerminus))
    if operations == "/":
        if int(answer) == num1/num2:
            print("Correct")
            correct_answers = correct_answers+1
        else:
            answerdivide = num1/num2
            print("Wrong",str(num1),"/",str(num2),str(answerdivide))
    if operations == "*":
        if int(answer) == num1*num2:
            print("Correct")
            correct_answers = correct_answers+1
        else:
            answermultiply = num1*num2
            print("Wrong",str(num1),"*",str(num2),str(answermultiply))
    return correct_answers
    
    
    
for repeat in range(number_of_question):
    elements = make_question()
    answer=(input((elements[0])))
    try:
        if int(answer) == answer:
             int(answer)
    except ValueError:
        print("Please enter a number")
        continue
    correct_answers = check_answers(elements[3],elements[1],elements[2],score) 
    score = correct_answers
    
print("You got:",str(correct_answers),"/",str(number_of_question))