HISTORY_FILE="history.txt"

def show_history():
    file=open(HISTORY_FILE,'r')
    lines =file.readlines
    if len(lines)==0:
        print("no history")

    else:
        for line in reversed(lines):
            print(line.strip())

    file.closed()

def clearhistory():
    file=open(HISTORY_FILE,'w')
    file.close()
    print("history cleared")

def save_to_history(equation,result):
    file=open(HISTORY_FILE,'a')
    file.write(equation + "=" + str(result) + "\n")
    file.close()

def calculations(user_input):
    parts=user_input.split()
    #split divides into diff parts
    if len(parts)!=3:
        print("invalid input")
        return
    num1=float(parts[0])
    operator=parts[1]
    num2=float(parts[2])
    if operator =="+":
        result = num1+num2
    elif operator =="-":
        result = num1-num2
    elif operator =="*":
        result = num1*num2
    elif operator =="/":
        if num2==0:
            print("invalid operations")
            return
        result = num1/num2
    else:
        print("invalid operations")

    result = int(result)
    print("result is:",result)
    save_to_history(user_input,result)
       

def main():
    print("this is your simple calculator")
    while True:
        user_input=input("enter calculation(+,-,*,/)  or a command(history ,clear or exit) ::")
        if user_input =='exit':
            print("good bye")
        elif user_input == 'history':
            show_history()
        elif user_input == 'clear':
            clearhistory()
        else:
            calculations(user_input)


main()