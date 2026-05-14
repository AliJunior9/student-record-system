print("*********** STUDENT RECORD SYSTEM **********")
record = {"name":[] , "age":[] , "grade":[] }

all_grades = ("a", "b" , "c" , "d" , "e" , "f")

def add_student():
    name = input("ENTER NAME : ")
    age = int(input("ENTER AGE : "))
    grade = input("ENTER GRADE : ")
    if grade.lower()  not in all_grades :
        print("INVALID GRADE !!!")
    else:
        record["grade"].append(grade.upper())

        record["name"].append(name)
        record["age"].append(age)
    
    
        print("  STUDENT ADDED ")

#add_student()
#add_student()

def view_students():
    print("   BELOW IS  THE CURRENT STUDENT RECORD  ")
    for   values in record.items():
        print(values)


#view_students()

def search_student():
    searching =  input("ENTER THE STUDENTS NAME : ")
    if searching in record["name"]:
        print("STUDENT FOUND")
        index = record["name"].index(searching)
        print(f"HERE IS THE RECORD : {record['name'][index]} is {record['age'][index]} years old and has a grade of {record['grade'][index]}")
    else:
        print("STUDENT NOT FOUND")


#search_student()


def update_info():
    to_update = input(" ENTER NAME OF STUDENT YOU WANT TO UPDATE: ")
    if to_update in record["name"]:

        index = record["name"].index(to_update)
        print("NAME  | AGE | GRADE |")
        print(f"{record["name"][index]}    | {record['age'][index]}   | {record['grade'][index]}     |")
        print("""       1. UPDATE NAME 
        2. UPDATE AGE 
        3. UPDATE GRADE """)
        update = input("WHAT DO YOU WANT TO UPDATE HERE ? :  " )
        if update == "1":
            new_name = input("ENTER NEW NAME: ")
            old_name = record["name"][index]
        
            record["name"].remove(old_name)
            record["name"].insert(index , new_name)
        

        elif update == "2":
            new_age = input("ENTER NEW AGE: ")
            old_age = record["age"][index]
        
            record["age"].remove(old_age)
            record["age"].insert(index , new_age)

        elif update == "3":
            new_grade = input("ENTER NEW GRADE: ")
            old_grade = record["grade"][index]
        
            record["grade"].remove(old_grade)
            record["grade"].insert(index , new_grade)

        else:
            print("INVALID INPUT !!!!!")


        print(f"NEW RECORD IS {record}")
    else:
        print("RECORD NOT FOUND")

#update_info()

def delete_student():
    to_delete = input("ENTER STUDENTS NAME : ")
    if to_delete in record["name"]:

        factor = record["name"].index(to_delete)
        print(f"YOU ARE ABOUT TO DELETE {to_delete}'s RECORD : {record['name'][factor]} , AGE:{record['age'][factor]} , GRADE : {record['grade'][factor]}")
        confirm = input("DO YOU WANT TO CONTINUE ? : (Y for YES/ N for NO) : ")
        if confirm.lower() == "y":
            record["name"].pop(factor)
            record["age"].pop(factor)
            record["grade"].pop(factor)
            print(f"DELETE SUCCESSFUL , NEW RECORD IS : {record}")
        
        elif confirm.lower() == "n":
            print("OPERATION CANCELLED")

        else:
            print("INVALID INPUT")

    else:
        print("STUDENT NOT FOUND")

#delete_student()

def main():
    print("WELCOME")
    while True:

        print("""1. ADD A STUDENT
2. VIEW ALL STUDENTS
3. SEARCH STUDENT 
4. UPDATE A STUDENT INFO
5. DELETE STUDENT 
6. EXIT """)
        task = input("SELECT TASK : ")
        while True:
            if task == "1":
        
                add_student()
                confirmation = input(" ADD ANOTHER STUDENT? : (Y FOR YES / N FOR NO) ; ")
                if confirmation.lower() == "y":
                    continue
                elif confirmation.lower() == "n":
                    break
                else : 
                    print("INVALID INPUT")
                    continue


            elif task == "2":
                view_students()
                progress = input(" PRESS C to CONTINUE : ")
                if progress.lower() == "c":
                    break
                else:
                    print("INVALID INPUT")
                    continue


            elif task == "3":
                search_student()
                confirmation = input(" SEARCH ANOTHER STUDENT? : (Y FOR YES / N FOR NO) ; ")
                if confirmation.lower() == "y":
                    continue
                elif confirmation.lower() == "n":
                    break
                else : 
                    print("INVALID INPUT")
                    continue


            elif task == "4":
                update_info()
                confirmation = input(" UPDATE  ANOTHER STUDENT? : (Y FOR YES / N FOR NO) ; ")
                if confirmation.lower() == "y":
                    continue
                elif confirmation.lower() == "n":
                    break
                else : 
                    print("INVALID INPUT")
                    continue


            elif task == "5":
                delete_student()
                confirmation = input(" DELETE  ANOTHER STUDENT? : (Y FOR YES / N FOR NO) ; ")
                if confirmation.lower() == "y":
                    continue
                elif confirmation.lower() == "n":
                    break
                else : 
                    print("INVALID INPUT")
                    continue
            

            elif task == "6" :
                print(" EXITING THE STUDENT RECORD SYSTEM..........")
                print("BYEEEE")
                return


            else:
                print("INVALID INPUT")
                break
                

        
main()