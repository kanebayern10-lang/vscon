with open("story.txt","r") as f:
    story=f.read()
  
words=set()
startofword=-1

targetstart = "<"
targetend=">"

for i,char in enumerate(story):
    if char == targetstart:
        startofword = i

    if char ==targetend and startofword !=-1:
        word=story[startofword:i+1]
        # slicing in python to include the whole word
        words.add(word)
        startofword=-1

answers ={}
for word in words:
    answer = input("enter the words for"+word+":")
    answers[word] = answer

for word in words:
    story.replace(word,answers[word])

print(story)

        
