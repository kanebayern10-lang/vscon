# trivia game
questions={

"i am a boy":"yes",
"i am studying":"engineering",
"my fav sports is":"football",
"my fav movie ":"dark knight",
"my school name":"mvebs",
"total no of vehicles":"3",
"my father name":"keshav shah"
# "what is the engine capacity of my bike":"350"
# "rainy season kun mahina ma hunxa":"june to august"
#  "hamro kukur ko naam k ho":"shifu"
}
import random
def listofquestions():
    questionlist=list(questions.keys())
    # .keys means that it will only refer the q part of above list
    totalquestion= 5
    score=0

    selectedquestion=random.sample(questionlist,totalquestion)


    # will select 3 of random q from qlist and will give it to us
    for idx, question in enumerate(selectedquestion):
        # idx here shows position and qquestion here shows the value
        print(f"{idx + 1}.{question}")
        # means 0+1,(any random q from selected q)
        answer = input("your answer is = ").lower().strip()
        # .lower means conv in lower case and .strip means that it will remove any extra space in our answer
        correctanswer=questions[question]
        if answer == correctanswer.lower():
            print("correct\t \n")
            score=score+1
        else:
            print(f"\t wrong  : correct answer is {correctanswer}\n")
    print("game over :total score is:",score)


listofquestions()
