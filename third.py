# trivia game
questons={

"i am a boy":"yes",
"i am studying":"eng",
"my fav sports is":"football",
"my fav movie ":"dark knight",


}
import random
def listofq():
    qlist=list(questons.keys())
    totalq= 3
    score=0

    selectedq=random.sample(qlist,totalq)


    # will select 3 of random q from qlist and will give it to us
    print(selectedq)