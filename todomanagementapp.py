import json

file_name ="todo_list.json"
{"tasks":[

]}



def load_tasks():
    try:
        with open(file_name,"r") as file:
          return json.load(file)
        
    except:
        return{"tasks":[]}
def save_tasks(tanks):
    try:
        with open(file_name,"w") as file:
          return json.dump(file)
        
    except:
        print("failed to save")
def view_tasks(tasks):
    description =input("enter tasks discprition :").strip()
    if description:
        tasks["tasks"].append({})
def create_tasks():
    pass
def mark_task_complete():
    pass
def main():
    save_tasks({"tasks":["saved tasks"]})
    tasks=load_tasks()
    print(tasks)

    while True:
        print("\n Todo list manager")
        print("1.view tasks")
        print("2.add tasks")
        print("3.complete tasks")
        print("4.exit")
        
        choice=input("enter your choice: ").strip().lower()

        if choice == "1":
            view_tasks()
        elif choice == "2":
            create_tasks()
        elif choice == "3":
            mark_task_complete()
        elif choice == "4":
             print("end")
             break
        else:
            print("envalid choice:")


        