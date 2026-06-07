import os
# Function to add a new employee record to the file
def add_employee(file):
        try:                        #in append mode if there is no file, it will create new file.
            if os.path.isfile(file): #to avoid that we are making sure its the same file.
                # Prompt user for employee details
                id_num = int(input("Enter the Employee ID: "))
                name = input("Enter the Name: ")
                department = input("Enter the Department: ")
                position = input("Enter the Position: ")
                salary = input("Enter the Salary: ")
                new_employee = f"{id_num},{name},{department},{position},{salary}\n"
                # Open file in append mode and read mode ('a+') to add new employee

                f=open(file,"a+")
                f.seek(0) # Move cursor to the start of the file to read its content
                ff=f.readlines()
                for line in ff:  # Check if employee ID already exists in the file
                    w=line.strip().split(",")
                    if id_num==int(w[0]):
                        print("this ID already exists.")
                        break
                else: 
                    f.write(new_employee) # ID does not exist, write new employee record to fil
                    print("employee added successfully.")
                f.close()
            else:
                # File does not exist, raise an error
                raise FileNotFoundError
                
        except FileNotFoundError:
            print(f"The file '{file}' does not exist.")
            
        except:
            print("Failed to add employee record. please try again.")                           

#add_employee("records.txt")
# Function to update an existing employee record in the file
def update_employee(file,id_num):
    try:
          # Present update options to the user
        choice=int(input("what would you like to update?\noptions: 1,2,3,4\n1.Name\n2.Department\n3.Position\n4.Salary\nenter:"))
         # Open file in read mode
        f=open(file,"r")
        ff=f.readlines()
        f.close()
        # Iterate through each line in the file to find the employee by ID
        for line in ff:
            w=line.strip().split(",")
            if id_num==int(w[0]):
                val=input("enter new value: ")
                  # Replace the old value with the new value in the chosen field
                updated=line.replace(w[choice],val)
                ff[ff.index(line)]=updated
                # Open file in write mode to overwrite with updated records
                a=open(file,"w")
                a.writelines(ff)
                a.close()
                print("successfully updated.\n",updated)
                break
        else:
             # Employee ID not found in the file
            print("ID not found in directory.")
    except ValueError:
        print("Error. please enter a number.")
    except FileNotFoundError:
        print(f"The file '{file}' does not exist.")

#update_employee("records.txt",1003)
# Function to delete an employee record from the file
def delete_employee(file,id_num):
    try:
         # Open file in read mode to read all lines
        f=open(file,"r")
        ff=f.readlines()
        f.close()
         # Iterate through each line to find the employee by ID and remove it
        for line in ff:
            w=line.strip().split(",")
            if id_num==int(w[0]):
                ff.remove(line)
                # Open file in write mode to overwrite with the remaining records
        a=open(file,"w")
        a.writelines(ff)
        a.close()
    except FileNotFoundError:
        print(f"The file '{file}' does not exist.")

#delete_employee("records.txt",1004)
# Function to search for an employee record in the file by Name, Department, or Position

def search_employee(file):
    try:
        # Prompt user for search criteria
        choice=int(input("what do you want to search for??\noptions: 1,2,3\n1.Name\n2.Department\n3.Position\nenter:"))
         # Open file in read mode to read all lines
        f=open(file,"r")
        ff=f.readlines()
        f.close()
         # Search based on user's choice
        if choice==1:
            name=input("enter the full name:")
            for line in ff:
                w=line.split(",")
                if name.lower()==w[1].lower():
                    found_entry=line
                    print(line)
        if choice==2:
            dept=input("enter the department:")
            print("employee records in",dept,":\n")
            for line in ff:
                w=line.split(",")
                if dept.lower()==w[2].lower():
                    print(line)
        if choice==3:
            post=input("enter the employee position:")
            print("employee records of",post,":\n")
            for line in ff:
                w=line.split(",")
                if post.lower()==w[3].lower():
                    print(line)

    except FileNotFoundError:
        print(f"The file '{file}' does not exist.")
    except ValueError:
        print("error. please enter a number.")
    except:
        print("Search not found. please try again.")
        
#search_employee("records.txt")
# Function to list all employees sorted by their last name
def list_employees_by_lastname(file):
    try:
        with open(file, "r") as f:
            employees = f.readlines()

        employees_lastnames = []
         # Extract last names and keep the full record for sorting
        for line in employees:
            details = line.strip().split(",") 
            name = details[1].strip()  
            last_name = name.split(" ")[-1].lower()
            employees_lastnames.append((last_name, line.strip()))  

# Sort the employees by last name
        employees_lastnames.sort(key=sort_by_lastname)

# Print sorted list of employees
        for employee_details in employees_lastnames:
            print(employee_details[1])  

    except FileNotFoundError:
        print(f"The file '{file}' does not exist.")
#function to return the last name for sorting

def sort_by_lastname(employee):
    return employee[0]

#list_employees_by_lastname("records.txt")


