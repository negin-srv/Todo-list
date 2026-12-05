import csv
from pathlib import Path
from datetime import datetime 
from colorama import Fore,Style,init
init(autoreset=True)

class Task :
    def __init__(self,name,description,priority,date = None , completed = False):
        self.name = name
        self.description = description
        self.priority = priority
        self.date = date if date else datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.completed = completed

    def __str__(self):
        priority_map = {1 : "high" , 2 : "medium" , 3 : "low" , 4 : "4" , 5 : "5" , 6 : "6" , 7 : "7" , 8 : "8" , 9 : "9" , 10 : "10"}
        priority_text = priority_map.get(self.priority,"unknown")
        status = "completed" if self.completed else "incompleted"
        return f"name : {self.name} | description : {self.description} | priority : {priority_text} | date : {self.date} | status : {status}"
    
    def status_of_tasks (self) :
        self.completed = not self.completed 
        print (f"task '{self.name}' status change to : {'completed' if self.completed else 'incompleted'}")


class To_Do_List:
    def __init__(self):
        self.tasks = []


    def Add_task (self,task):
        self.tasks.append(task)
        print("task added successfully.")
        self.Show_task()


    def Edit_task(self):
        self.Show_task()
        num = int(input("enter number of task that you want to edit :"))
        if  num < 1 or num > len(self.tasks) :
            print ("invalid num. enter again")
            return
        task = self.tasks[num - 1]
        parts = int(input("wich part of task do you want to edit?{1)name , 2)description , 3)priority} ?"))
        if parts in [1,2,3]:
            if parts == 1 :
                new_name = input("enter new name :")
                task.name = new_name
            elif parts == 2 :
                new_description = input("enter new description :")
                task.description = new_description
            elif parts == 3 :
                while True:
                    new_priority = input("Enter new priority (1-10): ")
                    if new_priority.isdigit() and 1 <= int(new_priority) <= 10:
                        task.priority = int(new_priority)
                        break
                    else:
                        print("Invalid priority, try again.")
            else:
                print("invalid choice.")
                return
        print("task eited.")
        self.Show_task()


    def Remove_task (self,index):
        if 0 <= index < len(self.tasks ):
            remove = self.tasks.pop(index)
            print (f"task '{remove.name}' removed successfully.")
        else:
            print("invalid task number.")


    def Show_task (self):
        if not self.tasks :
            print("none")
            return
        print("\n TO DO LIST :")
        
        incomleted_task = []
        completed_task = []
        for i,task in enumerate (self.tasks , start=1):
            if task.completed :
                completed_task.append((i , task))
            else : 
                incomleted_task.append((i,task))

        print("\n -- incompleted tasks --")
        for i,task in incomleted_task :
            if task.priority in [1,2,3] :
                print(f"{i}.{Fore.RED}{Style.BRIGHT}{task}{Style.RESET_ALL}")
            else :
                print(f"{i}.{Fore.LIGHTBLUE_EX}{Style.BRIGHT}{task}{Style.RESET_ALL}")

        print("\n -- completed tasks --")
        for i,task in completed_task :
                print(f"{i}.{Fore.GREEN}{Style.BRIGHT}{task}{Style.RESET_ALL}") 


    def sort_by_priority (self):
        self.tasks.sort(key = lambda tasks : tasks.priority)
        print("Tasks sorted by priority:")
        for task in self.tasks:
            print(task)
        

    def Save_in_csv(self,filename):
        with open (filename , mode='w' , newline='' , encoding='utf-8') as file :
            writer = csv.writer(file)
            writer.writerow(['name' , 'description' , 'priority' , 'date' , 'completed'])

            for  tasks in self.tasks :
                writer.writerow([tasks.name, tasks.description, tasks.priority, tasks.date, tasks.completed])


    def Load_from_csv(self,filename):
        try :
            with open (filename , mode='r' , encoding='utf-8') as file :
                reader = csv.DictReader(file)
                self.tasks = []

                for row in reader :
                    task = Task(
                        name = row['name'],
                        description = row['description'],
                        priority = int (row['priority']),
                        date = row['date'],
                        completed = row.get ('completed','false').lower() == 'true'
                    )
                    self.tasks.append(task)

                print(f"Tasks loaded from {filename} successfully.")
        except FileNotFoundError:
            print(f"No file named {filename} found.")


def main():
    print("Program started")
    to_do_list = To_Do_List()
    filename = Path(__file__).resolve().parent / "tasks.csv"
    to_do_list.Load_from_csv(filename)

    while True :
        print("<TO DO LIST>".center(40,"*"))
        print("Menu:")
        print("1. Show tasks")
        print("2. Add tasks")
        print("3. Edit tasks")
        print("4. Remove tasks")
        print("5. sort tasks")
        print("6. Save tasks")
        print("7. Load tasks")
        print("8 .status of tasks")
        print("9. Exit")
        print(" GOOD LUCK :)".center(40,"*"))
        print("\n")
    
        choice = input("Enter your choice (1-9): ")
        if choice == '1' :
            to_do_list.Show_task()

        elif choice == '2' :
            name = input("enter task name :")
            description = input("enter task description :")
            while True:
                priority_input = input("Enter task priority (1 to 10): ").strip()
                if priority_input.isdigit() and 1 <= int(priority_input) <= 10:
                    priority = int(priority_input)
                    break
                print("Invalid priority. Please enter a number between 1 and 10.")

            task = Task(name,description,int(priority))
            to_do_list.Add_task(task)

        elif choice == '3' :
            to_do_list.Edit_task()

        elif choice == '4' :
            to_do_list.Show_task()
            try :
                index = int(input("enter which index do you want to remove?"))
                to_do_list.Remove_task(index -1)
            except ValueError :
                print ("invalid index. enter a num.")
            
            to_do_list.Show_task()
        elif choice == '5' :
            to_do_list.sort_by_priority()
            print ("tasks sorted by priority.")

        elif choice == '6' :
            to_do_list.Save_in_csv(filename)
            print("saved successfully.")

        elif choice == '7' :
            to_do_list.Load_from_csv(filename)

        elif choice == '8' :
            to_do_list.Show_task()
            num = int(input("enter number of task you completed :"))
            if 1 <= num <= len(to_do_list.tasks) :
                to_do_list.tasks[num-1].status_of_tasks()
                to_do_list.Show_task()
            else :
                print("invalid task number.")

            print("task completed. ✅")

        elif choice == '9':
            print("Exiting program. Goodbye!")
            break

        else :
            print("Invalid choice. Please enter a number between 1 and 9.")

if __name__ == "__main__":
    main()




