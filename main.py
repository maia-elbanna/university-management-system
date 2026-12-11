import datetime

def getData(filename):                                                                                                   # TO EXTRACT DATA FROM .TXT FILES
    data = []
    try:
        with open(filename, 'r') as sourceFile:
            for line in sourceFile:
                lineList = line.strip().split(",")
                data.append(lineList)
        return data
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None

studentMasterList = getData('Student Master File.txt')                                                                    # STORING CONTENT IN LISTS
Attendance = getData("Attendance.txt")
Courses = getData("Courses.txt")
Payment_info = getData("Payment Information.txt")
Personal_infoL = getData("Personal Information - Lecturer.txt")
Personal_infoS = getData("Personal Information - Students.txt")
Modules = getData("Modules.txt")
Grades = getData("Grades.txt")
Scredentials = getData("students_credentials.txt")
Lcredentials =getData("lecturers_credentials.txt")
Rcredentials = getData("registrar_credentials.txt")
Acredentials = getData("accountant_credentials.txt")
ADMINcredentials = getData("administrator_credentials.txt")
record = []

def tp_validation(filename):                                                                                            # VALIDATING TP NUMBER IS EXISTING
    found = False
    while not found:
        TP_No = input("Enter the students TP Number: ").upper().strip()
        try:
            with open(filename, "r") as file:
                lines = file.readlines()
                for line in lines:
                    lineList = line.strip().split(',')
                    if filename == "Grades.txt" or filename == "Attendance.txt" or filename == "Personal Information - Lecturer.txt":
                        if lineList[3].strip() == TP_No:
                            print("Valid TP Number")
                            found = True
                            break
                    elif filename == "Student Master File.txt" or filename == "Payment Information.txt" or filename == "Personal Information - Students.txt":
                        if lineList[0].strip() == TP_No:
                            print("Valid TP Number")
                            found = True
                            break
                    elif filename == "students_credentials.txt":
                        if lineList[2].strip() == TP_No:
                            print("Valid TP Number")
                            found = True
                            break
                if not found:
                    print("Invalid TP Number, Try again")
        except FileNotFoundError:
            print("File Not Found")
    return TP_No

def lecturer_code_validation(filename):  # VALIDATING LECTURER ID
    found = False
    while not found:
        Lcode = input("Enter the lecturers ID number: ").upper().strip()
        try:
            if filename == "Personal Information - Lecturer.txt":
                with open("Personal Information - Lecturer.txt", "r") as file:
                    lines = file.readlines()
                    for line in lines:
                        lineList = line.strip().split(',')
                        if lineList[0].strip() == Lcode:
                            print("Valid Lecturer ID")
                            found = True
                            break
            if filename == "Modules.txt":
                with open("Modules.txt", "r") as file:
                    lines = file.readlines()
                    for line in lines:
                        lineList = line.strip().split(',')
                        if lineList[3].strip() == Lcode:
                            print("Valid Lecturer ID")
                            found = True
                            break
            if filename == "lecturers_credentials.txt":
                with open("lecturers_credentials.txt", "r") as file:
                    lines = file.readlines()
                    for line in lines:
                        lineList = line.strip().split(',')
                        if lineList[2].strip() == Lcode:
                            print("Valid Lecturer ID")
                            found = True
                            break
            if not found:
                print("Invalid Lecturer ID, Try again")
        except FileNotFoundError:
            print(f"Error: {filename} not found. Please check the file name and try again.")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            break
    return Lcode

def module_code_validation():                                                                                            # VALIDATING MODULE CODE EXISTS
    found = False
    while not found:
        module_code = input("Enter the module code: ").upper().strip()
        try:
            with open("Modules.txt", "r") as file:
                lines = file.readlines()
                for line in lines:
                    lineList = line.strip().split(',')
                    if lineList[0].strip() == module_code:
                        print("Valid Module Code")
                        found = True
                        break
                if not found:
                    print("Invalid Module Code, Try again")
        except FileNotFoundError:
            print("Error: 'Modules.txt' not found. Please check the file and try again.")
            break
    return module_code

def delete_blank_lines(filename):
    try:
        with open(filename, "r") as file:
            lines = file.readlines()  # Read all lines into a list
        non_blank_lines = [line for line in lines if line.strip()]  # Filter out blank lines
        with open(filename, "w") as file:
            file.writelines(non_blank_lines)  # Write the non-blank lines back to the file
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def Add_data(filename, SD):                                                                                              # ADD RECORDS TO .TXT FILES
    try:
        with open(filename, 'a') as file:
            record_string = "\n" + ",".join(map(str, SD))
            file.write(record_string)
        delete_blank_lines(filename)
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def view_data(filename):                                                                                                 # PRINT DATA FROM .TXT FILES
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print(content)
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def generate_Modular_code(course_name):                                                                                  # TO GENERATE COURSE CODES
    course_name = course_name.strip()
    if len(course_name) < 3:
        raise ValueError("Course name must have at least 3 characters.")
    course_code = course_name[:3].upper()
    numeric_suffix = len(course_name)
    course_code += str(numeric_suffix)
    return course_code

def generate_student_TP():                                                                                               # TO GENERATE TP NUMBERS
    found = False
    new_TP = "TP0" + str(len(studentMasterList))
    try:
        with open("Student Master File.txt", "r") as file:
            lines = file.readlines()
            for line in lines:
                lineList = line.strip().split(',')
                if lineList[0] == new_TP:
                    found = True
                    print("TP Number Already Exists")
            if not found:
                return new_TP
    except FileNotFoundError:
        print("Error: 'Student Master File.txt' not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def student_records(Name):  # STORING NEW STUDENT RECORDS
    while True:  # Record Data Input
        TP_No = generate_student_TP()
        department = input("Enter the students department: ")
        course = input("Enter the students course: ")
        contact_no = int(input("Enter the students contact number: "))
        while contact_no > 10 or contact_no < 10:
            contact_no = int(input(
                "\nContact Number Entered Is Invalid \n" + "Example: 0123456789 Must be 10 digits long \n" + "Enter the students contact number: "))
        tuition = int(input("Enter the students tuition fees: "))
        p_status = input("Enter the students payment status: ").capitalize()
        date = datetime.date.today()
        while valid == 0:
            if p_status.capitalize() == "Paid":
                outstanding = 0
                valid = 1
            elif p_status.capitalize() == "Unpaid":
                outstanding = tuition
                valid = 1
            else:
                p_status = input("Invalid Payment Status\n" + "Enter Paid or Unpaid\n" + "Enter the students payment status: ").capitalize()
        SD = [TP_No, Name.title(), course.title(), department.capitalize(), contact_no, tuition, p_status.capitalize(),date, outstanding]
        record = [TP_No, Name.title(), course.title(), department.capitalize(), contact_no]
        return TP_No, SD, record

def delete_data(filename, ID_TP, Module_code=0):  # DELETING RECORDS FROM .TXT FILES
    if filename == "Student Master File.txt" or filename == "Payment Information.txt" or filename == "Personal Information - Students.txt" or filename == "students_credentials.txt" or filename == "Personal Information - Lecturer.txt" or filename == "lecturers_credentials.txt":
        if filename == "Student Master File.txt" or filename == "Payment Information.txt" or filename == "Personal Information - Students.txt" or filename == "Personal Information - Lecturer.txt":
            search_column = 0
        elif filename == "lecturers_credentials.txt" or filename == "students_credentials.txt":
            search_column = 2
        with open(filename, "r") as file:
            lines = file.readlines()
        filtered_lines = []
        found = False
        for line in lines:
            lineList = line.strip().split(',')
            if lineList[search_column].strip() == ID_TP:
                found = True
            else:
                filtered_lines.append(line)
    if filename == "Grades.txt" or filename == "Attendance.txt":
        search_column = 3
        try:
            with open(filename, "r") as file:
                lines = file.readlines()
        except FileNotFoundError:
            print("File Not Found")
        filtered_lines = []
        found = False
        for line in lines:
            lineList = line.strip().split(',')
            if lineList[search_column].strip() == ID_TP and lineList[0] == Module_code:
                found = True
            else:
                filtered_lines.append(line)
    if found:
        try:
            with open(filename, "w") as file:
                file.writelines(filtered_lines)
                print(f"Record has been deleted.")
        except FileNotFoundError:
            print("File Not Found")
    if not found:
        print("Record Does Not Exist")

def view_specific_data(filename, search_column, search_value):                                                           # PRINT SPECIFIC RECORDS FROM .TXT FILES
    try:
        with open(filename, 'r') as file:
            raw_data = file.readlines()
        found = False
        for line in raw_data:
            lineList = line.strip().split(',')
            if len(lineList) > search_column and lineList[search_column].strip() == search_value:
                print(lineList)
                found = True
        if not found:
            print(f"No records found with {search_value} in column {search_column}.")
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def Grade_Change():
    grade = ""
    percentage = int(input("Enter the student's percentage: "))  # Grade determination logic
    if percentage >= 80 and percentage <= 100:
        grade = "A+"
    elif 75 <= percentage <= 79:
        grade = "A"
    elif 70 <= percentage <= 74:
        grade = "B+"
    elif 65 <= percentage <= 69:
        grade = "B"
    elif 60 <= percentage <= 64:
        grade = "C+"
    elif 55 <= percentage <= 59:
        grade = "C"
    elif 50 <= percentage <= 54:
        grade = "C-"
    elif 40 <= percentage <= 49:
        grade = "D"
    elif percentage < 40:
        grade = "F"
    else:
        print("Invalid percentage")
        return None
    return grade, percentage

search_column = 0
def update_Data(filename):                                                                                               # UPDATING DATA IN PRE-EXISTING RECORDS
    try:
        TP_No = tp_validation(filename)
        if filename == "Grades.txt":
            try:
                grade, percentage = Grade_Change()
                module_code = module_code_validation()
                search_column = 4
                desired_value = percentage
                for i in range(1, 3):
                    for line in Grades:
                        if line[3].upper().strip() == TP_No and line[0].upper().strip() == module_code:
                            index = Grades.index(line)
                            Grades[index][search_column] = desired_value
                            updated = Grades[index]
                            filtered_lines = []
                            for line in range(0, Grades.index(line)):
                                filtered_lines.append(Grades[line])
                            for line in range(index + 1, len(Grades)):
                                filtered_lines.append(Grades[line])
                            with open(filename, 'w') as file:
                                for line in filtered_lines:
                                    file.write("\n" + ",".join(line))
                            Add_data("Grades.txt", updated)
                            delete_blank_lines("Grades.txt")
                            search_column = 5
                            desired_value = grade
            except Exception as e:
                print(f"Error updating Grades: {e}")

        elif filename == "Student Master File.txt" or filename == "Personal Information - Students.txt":
            try:
                choice = int(input("What would you like to edit? \n" + "1.Department \n" + "2.Course \n" + "3.Contact Number \n" + "Enter your choice: "))
                if choice == 1:
                    search_column = 3
                elif choice == 2:
                    search_column = 2
                elif choice == 3:
                    search_column = 4
                for line in studentMasterList:
                    if line[0] == TP_No:
                        index = studentMasterList.index(line)
                        desired_value = input("Enter the updated data: ").capitalize()
                        studentMasterList[studentMasterList.index(line)][search_column] = desired_value
                        Personal_infoS[studentMasterList.index(line)][search_column] = desired_value
                        updated = studentMasterList[index]
                        updated2 = Personal_infoS[index]
                        filtered_lines = []
                        filtered_lines2 = []
                        for line in range(0, studentMasterList.index(line)):
                            filtered_lines.append(studentMasterList[line])
                            filtered_lines2.append(Personal_infoS[line])
                        for line in range(index + 1, len(studentMasterList)):
                            filtered_lines.append(studentMasterList[line])
                            filtered_lines2.append(Personal_infoS[line])
                        with open("Student Master File.txt", 'w') as file:
                            for line in filtered_lines:
                                file.write("\n" + ",".join(line))
                        Add_data("Student Master File.txt", updated)
                        delete_blank_lines("Student Master File.txt")
                        with open("Personal Information - Students.txt", 'w') as file:
                            for line in filtered_lines2:
                                file.write("\n" + ",".join(line))
                        Add_data("Personal Information - Students.txt", updated2)
                        delete_blank_lines("Personal Information - Students.txt")
            except Exception as e:
                print(f"Error updating Student Master File or Personal Information: {e}")

        elif filename == "Attendance.txt":
            try:
                m_code = module_code_validation()
                search_column = 5
                for line in Attendance:
                    if line[3].upper().strip() == TP_No and line[0].upper().strip() == m_code:
                        print(line)
                        index = Attendance.index(line)
                        desired_value = input("Enter the updated data (Present or Absent): ").upper()
                        Attendance[Attendance.index(line)][search_column] = desired_value
                        updated = Attendance[index]
                        filtered_lines = []
                        if desired_value == "PRESENT":
                            Attendance[Attendance.index(line)][4] = '100'
                        elif desired_value == "ABSENT":
                            Attendance[Attendance.index(line)][4] = '50'
                        else:
                            print("Invalid input")
                            return None
                        for line in range(0, Attendance.index(line)):
                            filtered_lines.append(Attendance[line])
                        for line in range(index + 1, len(Attendance)):
                            filtered_lines.append(Attendance[line])
                        with open(filename, 'w') as file:
                            for line in filtered_lines:
                                file.write("\n" + ",".join(line))
                        Add_data("Attendance.txt", updated)
                        delete_blank_lines('Attendance.txt')
            except Exception as e:
                print(f"Error updating Attendance: {e}")

        elif filename == "Payment Information.txt" or filename == "Student Master File.txt":
            try:
                search_column = 3
                for line in Payment_info:
                    if line[0].upper().strip() == TP_No:
                        index = Payment_info.index(line)
                        desired_value = input("Enter the updated status: ").capitalize()
                        Payment_info[Payment_info.index(line)][search_column] = desired_value
                        Payment_info[Payment_info.index(line)][4] = datetime.date.today()
                        Payment_info[Payment_info.index(line)][5] = 0
                        updated = Payment_info[index]
                        filtered_lines = []
                        for line in range(0, Payment_info.index(line)):
                            filtered_lines.append(Payment_info[line])
                        for line in range(index + 1, len(Payment_info)):
                            filtered_lines.append(Payment_info[line])
                        with open(filename, 'w') as file:
                            for line in filtered_lines:
                                file.write("\n" + ",".join(line))
                        Add_data("Payment Information.txt", updated)
                        delete_blank_lines('Payment Information.txt')
            except Exception as e:
                print(f"Error updating Payment Information: {e}")

        print("Record has been updated")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def Login(filename):  # TO LOGIN TO ACCOUNT
    found = False
    while True:
        print("------------------------LOGIN------------------------")
        Username = input("Enter Your Username: ")
        Password = input("Enter Your Password: ")
        try:
            with open(filename, 'r') as file:
                raw_data = file.readlines()
                for line in raw_data:
                    lineList = line.strip().split(',')
                    if Username.strip() == lineList[0].strip() and Password.strip() == lineList[1].strip():
                        if len(lineList) == 3:
                            ID = lineList[2].strip()
                        found = True
                        break
        except FileNotFoundError:
            print("File Not Found")
        except Exception as e:
            print(f"Error reading {filename}: {e}")
        if found:
            print("\n---------------------Login Successful-------------------------\n")
            try:
                if filename == "students_credentials.txt" or filename == "lecturers_credentials.txt":
                    if filename == "students_credentials.txt":
                        try:
                            with open("Personal Information - Students.txt", 'r') as file:
                                raw_data = file.readlines()
                                for line in raw_data:
                                    lineList = line.strip().split(',')
                                    if ID == lineList[0]:
                                        name = lineList[1]
                                        print(f"Hello {name}!")
                        except FileNotFoundError:
                            print("File Not Found")
                        except Exception as e:
                            print(f"Error reading Personal Information - Students.txt: {e}")

                    if filename == "lecturers_credentials.txt":
                        try:
                            with open("Personal Information - Lecturer.txt", 'r') as file:
                                raw_data = file.readlines()
                                for line in raw_data:
                                    lineList = line.strip().split(',')
                                    if ID == lineList[0]:
                                        name = lineList[1]
                                        print(f"Hello {name}!")
                        except FileNotFoundError:
                            print("File Not Found")
                        except Exception as e:
                            print(f"Error reading Personal Information - Lecturer.txt: {e}")
            except Exception as e:
                print(f"Error processing credentials: {e}")
            break
        else:
            print("\nInvalid Credentials, Try Again\n")

def startup(filename):
    if filename == "students_credentials.txt":
        database = Scredentials
    elif filename == "lecturers_credentials.txt":
        database = Lcredentials
    elif filename == "registrar_credentials.txt":
        database = Rcredentials
    elif filename == "accountant_credentials.txt":
        database = Acredentials
    elif filename == "administrator_credentials.txt":
        database = ADMINcredentials
    x = int(input("\n---------------------------------------------------\n" + "1.Sign in\n" + "2.Update Password \n" + "Enter Your Choice: "))
    if x == 1:
        Login(filename)
    if x == 2:
        found = False
        has_upper = False
        has_lower = False
        has_digit = False
        has_special = False
        error_messages = []
        special_characters = "!@#$%^&*()_+[]{}|;:,.<>?/~`"
        while not found:
            print("\nEnter Username And Password Given By The University")
            Username = input("Enter Your Username: ")
            Password = input("Enter Your Password: ")
            try:
                with open(filename, 'r') as file:
                    raw_data = file.readlines()
                    for line in raw_data:
                        lineList = line.strip().split(',')
                        if Username.strip() == lineList[0].strip() and Password.strip() == lineList[1].strip():
                            found = True
                if not found:
                    print("Invalid Credentials, Try Again")
            except FileNotFoundError:
                print("File Not Found")
                break
            except Exception as e:
                print(f"Error reading file {filename}: {e}")
                break
        if found == True:
            f = 1
            while f == 1:
                for line in database:
                    if line[0].strip() == Username:
                        index = database.index(line)
                        desired_value = input("Enter Your New Password: ")
                        error_messages = []
                if len(desired_value) < 8:
                    error_messages.append("\nPassword must be at least 8 characters long.")
                for char in desired_value:
                    if char.isupper():
                        has_upper = True
                    elif char.islower():
                        has_lower = True
                    elif char.isdigit():
                        has_digit = True
                    elif char in special_characters:
                        has_special = True
                    elif char.isspace():
                        error_messages.append("Password should not contain spaces.")
                        break
                if not has_upper:
                    error_messages.append("Password must contain at least one uppercase letter.")
                if not has_lower:
                    error_messages.append("Password must contain at least one lowercase letter.")
                if not has_digit:
                    error_messages.append("Password must contain at least one digit.")
                if not has_special:
                    error_messages.append("Password must contain at least one special character.")
                if error_messages:
                    for message in error_messages:
                        print(message)
                else:
                    print("Password is strong.")
                    database[index][1] = desired_value
                    updated = database[index]
                    filtered_lines = []
                    for line in range(0, index):
                        filtered_lines.append(database[line])
                    for line in range(index + 1, len(database)):
                        filtered_lines.append(database[line])
                    try:
                        with open(filename, 'w') as file:
                            for line in filtered_lines:
                                file.write("\n" + ",".join(line))
                    except FileNotFoundError:
                        print("File Not Found")
                    except Exception as e:
                        print(f"Error writing to {filename}: {e}")
                    Add_data(filename, updated)
                    delete_blank_lines(filename)
                    f = 2
        print("Credentials Have Been Updated")

def module_selection_output(filename):
    AttChoice = int(input("Enter the Module you would like to view Attendance for: \n" + "1.Introduction to Computer Science\n" + "2.Mechanics of Materials\n" + "3.Introduction to Psychology\n" + "4.Principles of Marketing\n" + "5.Human Anatomy\n" + "6.Environmental Science\n" + "7.General Physics\n" + "8.Financial Management\n" + "9.Data Structures and Algorithms\n" + "10.Thermodynamics\n" + "11.Software Engineering\n" + "12.Fluid Mechanics\n" + "13.Social Psychology\n" + "14.Microbiology\n" + "15.Ecology and Conservation\n"))
    if AttChoice == 1:
        TargetMod = "CS101"
    elif AttChoice == 2:
        TargetMod = "ME201"
    elif AttChoice == 3:
        TargetMod = "PY301"
    elif AttChoice == 4:
        TargetMod = "BM101"
    elif AttChoice == 5:
        TargetMod = "HS102"
    elif AttChoice == 6:
        TargetMod = "EN301"
    elif AttChoice == 7:
        TargetMod = "PH201"
    elif AttChoice == 8:
        TargetMod = "BM202"
    elif AttChoice == 9:
        TargetMod = "CS202"
    elif AttChoice == 10:
        TargetMod = "ME302"
    elif AttChoice == 11:
        TargetMod = "CS303"
    elif AttChoice == 12:
        TargetMod = "ME204"
    elif AttChoice == 13:
        TargetMod = "PY401"
    elif AttChoice == 14:
        TargetMod = "HS205"
    elif AttChoice == 15:
        TargetMod = "EN102"
    if AttChoice > 0 and AttChoice <= 15:
        try:
            with open(filename, 'r') as file:
                for line in file:
                    columns = line.strip().split(',')
                    if len(columns) > 0 and columns[0] == TargetMod:
                        print(line.strip())
        except FileNotFoundError:
            print("File Not Found")
    else:
        print("Invalid Module Selected")

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------
Exit = 0
while Exit == 0:
    choice = int(input("\n---------------------SELECT WHO'S USING UMS-------------------------\n"+"1.Administration \n" + "2.Lecturer \n" + "3.Student \n" + "4.Registrar \n" + "5.Accountant \n" + "6.Exit \n" + "Enter your choice: "))

    if choice == 1:#------------------------------------------------------------------------------------------------------- ADMINISTRATOR Code
        startup("administrator_credentials.txt")
        while True:
            choice = int(input('\n--  Administrator Menu  -- \n'+"1.Add New Course \n" + "2.Manage Students \n"  + "3.Manage lecturer \n" + "4.Generate Reports \n" + "5.View data \n" + "6.Exit \n Enter the number for your choice: "))
            if choice == 1:
                print('\n--  Add New Course  -- \n')
                course_name = input("Enter The Course Name: ")
                Credits = input("Enter the amount of credits: ")
                course_code = generate_Modular_code(course_name)
                SD = [course_code, course_name, Credits]
                Add_data("Courses.txt", SD)
            if choice == 2:
                print('\n--  Manage Students  -- \n')
                choice2 = int(input("Would you like to:\n" + "1.Add A New Student\n" + "2.Remove A Student\n"))
                if choice2 == 1:
                    print('\n--  Manage Students  --> Add A New Student -- \n')
                    TP_Num = generate_student_TP()
                    Name = input("Enter the student name: ")
                    Degree = input("Enter the student degree: ")
                    found = False
                    while not found:
                        with open("Student Master File.txt", 'r') as file:
                            lines = file.readlines()
                            for line in lines:
                                lineList = line.strip().split(',')
                                if lineList[2].strip() == Degree:
                                    found = True
                                    break
                            if not found:
                                Degree = input("Invalid Degree, Try again: ")
                                break
                    Department = input("Enter the department: ")
                    Contact_Number = input("Enter the contact number: ")
                    Fees = 1000
                    Status = input("Enter the student payment status: ").upper().strip()
                    Date = datetime.date.today()
                    if Status == "PAID":
                        Outstanding = 0
                    else:
                        Outstanding = Fees
                    SD = [TP_Num, Name, Degree, Department, Contact_Number, Fees, Status, Date, Outstanding]
                    record = [TP_Num, Name, Degree, Department, Contact_Number]
                    user = "user_tp0" + str(len(studentMasterList))
                    passw = (f"Tp0{str(len(studentMasterList))}_pass")
                    DS = [user, passw, TP_Num]
                    Add_data("students_credentials.txt", DS)
                    Add_data("Personal Information - Students.txt", record)
                    Add_data("Student Master File.txt", SD)
                if choice2 == 2:
                    print('\n--  Manage Students  --> Remove A Student -- \n')
                    TP_No =tp_validation("Student Master File.txt")
                    delete_data("Student Master File.txt",TP_No)
                    delete_data("Personal Information - Students.txt",TP_No)
                    delete_data("Payment Information.txt",TP_No)
                    delete_data("students_credentials.txt",TP_No)
                    delete_data("Attendance.txt",TP_No)
                    delete_data("Grades.txt",TP_No)
            if choice == 3:
                print('\n--  Manage Lecturers -- \n')
                choice3 = int(input("Would you like to:\n" + "1.Add A New Lecturer\n" + "2.Remove A Lecturer\n"))
                if choice3 == 1:
                    print('\n--  Manage Lecturers  --> Add A New Lecturer -- \n')
                    ID = "L0" + str(len(Personal_infoL))
                    name = input("Enter the lecturers name: ")
                    department = input("Enter the lecturers department: ")
                    contact_no = int(input("Enter the lecturers contact number: "))
                    SD = [ID, name, department, contact_no]
                    user = "lect_l0" + str(len(Personal_infoL))
                    passw = (f"l0{str(len(Personal_infoL))}_Secure")
                    DS = [user, passw, ID]
                    Add_data("Personal Information - Lecturer.txt", SD)
                    Add_data("lecturers_credentials.txt", DS)
                if choice3 == 2:
                    print('\n--  Manage Lecturers  --> Remove A Lecturer -- \n')
                    LecturerID = lecturer_code_validation("Personal Information - Lecturer.txt")
                    delete_data("Personal Information - Lecturer.txt", LecturerID)
                    delete_data("lecturers_credentials.txt", LecturerID)
            if choice == 4:
                print('\n--  Generate Reports -- \n')
                rep1 = int(input("Enter which type of report to generate: \n" + "1.Student" + "\n" + "2.Lecturer" + "\nEnter Your Choice: "))
                if rep1 == 1:
                    print('\n--  Generate Reports --> Student --\n')
                    TP_No = tp_validation("Grades.txt")
                    total_grade = 0
                    num_grades = 0
                    student_grades = {}
                    found = False
                    with open("Student Master File.txt", 'r') as file:
                        lines = file.readlines()
                        for line in lines:
                            hello = line.strip().split(',')
                            if hello[0] == TP_No:
                                with open("Grades.txt", 'r') as file:
                                    for line in file.readlines():
                                        bye = line.strip().split(',')
                                        if bye[4].strip() != "" and bye[4].strip() != "Percentage" and bye[
                                            3].strip() == TP_No:
                                            total_grade += float(bye[4].strip())
                                            num_grades = num_grades + 1
                                            if total_grade > 0:
                                                average_grade = total_grade / num_grades
                                                percentage = average_grade
                                                if percentage >= 80 and percentage <= 100:
                                                    grade = "A+"
                                                elif 75 <= percentage <= 79:
                                                    grade = "A"
                                                elif 70 <= percentage <= 74:
                                                    grade = "B+"
                                                elif 65 <= percentage <= 69:
                                                    grade = "B"
                                                elif 60 <= percentage <= 64:
                                                    grade = "C+"
                                                elif 55 <= percentage <= 59:
                                                    grade = "C"
                                                elif 50 <= percentage <= 54:
                                                    grade = "C-"
                                                elif 40 <= percentage <= 49:
                                                    grade = "D"
                                                elif percentage < 40:
                                                    grade = "F"
                                                found = True
                    if found == True:
                        print(f"The Student {TP_No} has an average grade of: {grade}")
                    else:
                        print(f"Student {TP_No} has no valid grades.")
                elif rep1 == 2:
                    print('\n--  Generate Reports --> Lecturer --\n')
                    LID = lecturer_code_validation("Personal Information - Lecturer.txt")
                    modules = []
                    with open("Modules.txt", "r") as file:
                        raw_data = file.readlines()
                    for line in raw_data:
                        lineList = line.strip().split(',')
                        if lineList[3].strip() == LID:
                            modules.append(lineList[0])
                    data = []
                    module_grades = []
                    total_grade = 0
                    num_grades = 0
                    found = False
                    for module in modules:
                        module_total = 0
                        module_count = 0
                        with open("Grades.txt", "r") as file:
                            grades_data = file.readlines()
                        for grade_line in grades_data:
                            grade_columns = grade_line.strip().split(',')
                            if grade_columns[0] == module and grade_columns[4].strip().isdigit():
                                module_total += float(grade_columns[4].strip())
                                module_count += 1
                        if module_count > 0:
                            average_grade = module_total / module_count
                            if 80 <= average_grade <= 100:
                                grade = "A+"
                            elif 75 <= average_grade < 80:
                                grade = "A"
                            elif 70 <= average_grade < 75:
                                grade = "B+"
                            elif 65 <= average_grade < 70:
                                grade = "B"
                            elif 60 <= average_grade < 65:
                                grade = "C+"
                            elif 55 <= average_grade < 60:
                                grade = "C"
                            elif 50 <= average_grade < 55:
                                grade = "C-"
                            elif 40 <= average_grade < 50:
                                grade = "D"
                            else:
                                grade = "F"
                            module_grades.append((module, grade, average_grade))
                            found = True
                    if found:
                        with open("Personal Information - Lecturer.txt", "r") as file:
                            for line in file:
                                columns = line.strip().split(',')
                                if columns[0].strip() == LID:
                                    print(f"\nLecturer Personal Data:\n{line.strip()}\n")

                        print("These Are The Lecturer's Average Grades Per Module:")
                        for module, grade, average in module_grades:
                            print(f"The Average Grade for the Module {module} is: {average:.2f} ({grade})")
                    else:
                        print("Average Grades Are Unavailable.")
                        with open("Personal Information - Lecturer.txt", "r") as file:
                            for line in file:
                                columns = line.strip().split(',')
                                if columns[0].strip() == LID:
                                    print(f"\nLecturer Personal Data:\n{line.strip()}\n")
                        print("This is the Lecturer Module Data:")
                        for module in modules:
                            print(module)
            if choice ==5:
                print('\n--  Data View -- \n')
                j = int(input("1.Student Data\n" + "2.Modules\n" + "\nEnter Your Choice: "))
                if j == 1:
                    view_data("Student Master File.txt")
                    i = int(input("1.Would you like to view the Attendance?\n" + "2.Total Number of students\n" + "3.View Grades\n" + "\nEnter Your Choice: "))
                    if i == 1:
                        print('\n--  Data View --> Student --> Attendance -- \n')
                        module_selection_output("Attendance.txt")
                    if i == 2:
                        print('\n--  Data View --> Student --> Total Students -- \n')
                        with open("Student Master File.txt", 'r') as file:
                            lines = file.readlines()
                            student_count = len([line for line in lines if line.strip()]) - 1
                            print(f"The Total Number Of Students Are: {student_count}")
                    if i == 3:
                        print('\n--  Data View --> Student --> Grades -- \n')
                        module_selection_output("Grades.txt")
                if j == 2:
                    print('\n--  Data View --> Lecturer -- \n')
                    view_data("Modules.txt")
            if choice == 6:
                print('Logging Out...\n')
                break
    elif choice == 2:#------------------------------------------------------------------------------------------------------- LECTURER Code
        startup("lecturers_credentials.txt")
        while True:
            print('\n--  Lecturer Menu  -- \n'+'1. View Assigned Modules  \n' + '2. Record Grades  \n' + '3. View Student List  \n' + '4. Track Attendance \n' + '5. View Student Grades \n' + '6.Exit \n')
            choice = int(input('Enter the number of your choice: '))
            if choice == 1:  # View Assigned Modules
                print('\n--  View Assigned Modules  -- \n')
                lecturerId = lecturer_code_validation("Modules.txt")
                view_specific_data('Modules.txt', 3, lecturerId.capitalize())
            elif choice == 2:  # Record Grades (Add and update)
                print('\n--  Record Grades  -- \n')
                subChoice = int(input("1.Add Grades \n" + "2.Update Grades \n"+"Enter your choice: \n"))
                if subChoice == 1:  # Add grades
                    print('\n--  Record Grades  --> Add Grades -- \n')
                    TP_No = tp_validation("Student Master File.txt")
                    module_code = module_code_validation()
                    with open("Grades.txt", "r") as file:
                        lines = file.readlines()
                        for line in lines:
                            lineList = line.strip().split(',')
                            if lineList[0].strip() == module_code.upper().strip() and lineList[3].strip() == TP_No.upper().strip():
                                break
                        if lineList[4].strip() == " ".strip() and lineList[0].strip() == module_code.upper().strip() and lineList[3].strip().upper() == TP_No.upper().strip():
                            moduleName = lineList[1].strip()
                            lecturerName = lineList[2].strip()
                            grade, percentage = Grade_Change()
                            search_column = 4
                            desired_value = percentage
                            for i in range(1, 3):
                                for line in Grades:
                                    if line[3].upper().strip() == TP_No and line[0].upper().strip() == module_code:
                                        index = Grades.index(line)
                                        Grades[index][search_column] = desired_value
                                        updated = Grades[index]
                                        filtered_lines = []
                                        for line in range(0, Grades.index(line)):
                                            filtered_lines.append(Grades[line])
                                        for line in range(index + 1, len(Grades)):
                                            filtered_lines.append(Grades[line])
                                        with open("Grades.txt", 'w') as file:
                                            for line in filtered_lines:
                                                file.write("\n" + ",".join(line))
                                        Add_data("Grades.txt", updated)
                                        delete_blank_lines("Grades.txt")
                                        search_column = 5
                                        desired_value = grade
                            print("Student Record Has Been Added")
                        else:
                            print("Student Already Has A Grade For This Module")
                elif subChoice == 2:  # Update Grades /
                    print('\n--  Record Grades  --> Update Grades -- \n')
                    update_Data("Grades.txt")
            elif choice == 3:  # View Student List /
                print('\n--  View Student List  --\n')
                courseCode = module_code_validation()
                view_specific_data('Grades.txt', 0, courseCode.upper())
            elif choice == 4:  # Track Attendance /
                print('\n--  Track Attendance  --\n')
                update_Data("Attendance.txt")
            elif choice == 5:  # View Student Grades /
                print('\n--  View Student Grades  --\n')
                LecturerID = lecturer_code_validation("Personal Information - Lecturer.txt")
                desired_value = ""
                with open("Personal Information - Lecturer.txt", "r") as file:
                    raw_data=file.readlines()
                    for line in raw_data:
                        LineList = line.strip().split(',')
                        if LineList[0] == LecturerID:
                            desired_value = str(LineList[1].strip())
                view_specific_data("Grades.txt", 2, desired_value)
            elif choice == 6:  # Exit /
                print('Logging Out...\n')
                break
            else:
                print('Error: Invalid choice. Please try again...')
    elif choice == 3:#------------------------------------------------------------------------------------------------------- Student Code
        startup("students_credentials.txt")
        while True:
            choice = int(input('\n--  Student Menu  -- \n'+ "1.View Modules \n" + "2.Enroll in module \n" + "3.View Grades \n" + "4.View Attendance \n" + "5.Un-enroll from module \n" + "6. Exit \n" + "Enter your choice: "))
            if choice == 1:
                print('\n--  View Modules  --\n')
                view_data("Modules.txt")
            elif choice == 2:
                print('\n--  Enroll in module  --\n')
                TP_No = tp_validation("Student Master File.txt")
                module_code = module_code_validation()
                with open("Grades.txt", "r") as file:
                    raw_data=file.readlines()
                    for line in raw_data:
                        LineList = line.strip().split(',')
                        if LineList[0] == module_code:
                            Module_name=LineList[1].strip()
                            lecturer=LineList[2].strip()
                SD =[module_code, Module_name, lecturer,TP_No,"",""]
                Add_data("Attendance.txt", SD )
                Add_data("Grades.txt", SD)
            elif choice == 3:
                print('\n--  View Grades  --\n')
                TP_No = tp_validation("Student Master File.txt")
                view_specific_data("Grades.txt",3,TP_No)
            elif choice == 4:
                print('\n--  View Attendance  --\n')
                TP_No = tp_validation("Attendance.txt")
                view_specific_data("Attendance.txt",3,TP_No)
            elif choice == 5:
                print('\n--  Un-enroll from module  --\n')
                TP_No = tp_validation("Attendance.txt")
                module_code = module_code_validation()
                delete_data("Attendance.txt",TP_No,module_code)
                delete_data("Grades.txt",TP_No,module_code)
            elif choice == 6:
                print('Logging Out...\n')
                break
    elif choice == 4:#------------------------------------------------------------------------------------------------------- REGISTRAR Code
        startup("registrar_credentials.txt")
        while True:
            choice = int(input('\n--  Registrar Menu  -- \n'+"1. Register New Students \n" + "2. Update Student Records \n" + "3. Manage Module Enrolments \n" + "4. Issue Transcripts \n" + "5. View Student Information \n" + "6. Exit \n " + "Enter your choice: "))
            if choice == 1:
                print('\n--  Register New Students  --\n')
                found = False
                while not found:
                    Name = input("Enter the students Name: ").title().strip()
                    with open("Student Master File.txt", "r") as file:
                        lines = file.readlines()
                        for line in lines:
                            lineList = line.strip().split(',')
                            if lineList[1].strip() == Name:
                                print("The Student Is Already Enrolled \n")
                                found = True
                if not found:
                    TP_No,SD, record = student_records(Name)
                    user = "user_tp0" + str(len(studentMasterList))
                    passw =(f"Tp0{str(len(studentMasterList))}_pass")
                    DS = [user, passw, TP_No]
                    Add_data("students_credentials.txt", DS)
                    Add_data("Student Master File.txt", SD)
                    Add_data("Personal Information - Students.txt", record)
            elif choice == 2:
                print('\n--  Update Student Records  --\n')
                update_Data("Student Master File.txt")
            elif choice == 3:
                print('\n--  Manage Module Enrolments  --\n')
                choice = int(input("Would you like to \n" + "1. Enroll a student to a module \n" + "2. Remove a student from a module \n" + "Enter your choice: "))
                if choice == 1:
                    print('\n-- Manage Module Enrolments  --> Enroll a student to a module --\n')
                    found = False
                    while not found:
                        TP_No = tp_validation("Student Master File.txt")
                        module_code = module_code_validation()
                        with open("Grades.txt", "r") as file:
                            lines = file.readlines()
                            for line in lines:
                                lineList = line.strip().split(',')
                                if lineList[3].strip() == TP_No and lineList[0] == module_code:
                                    print("The Student Is Already Enrolled In This Module\n")
                                    found = True
                        if not found:
                            record =[module_code, lineList[1], lineList[2], TP_No ," ", " "]
                            Add_data("Grades.txt", record)
                            Add_data("Attendance.txt", record)
                            found = True
                elif choice == 2:
                    print('\n-- Manage Module Enrolments  --> Remove a student from a module --\n')
                    TP_No = tp_validation("Grades.txt")
                    module_code = module_code_validation()
                    delete_data("Grades.txt",TP_No,module_code)
                    delete_data("Attendance.txt",TP_No,module_code)
            elif choice == 4:
                print('\n-- Issue Transcripts --\n')
                exists = False
                while not exists:
                    name = input("Enter the students name who you'd like to create a transcript for: ").title()
                    with open("Student Master File.txt", "r") as file:
                        lines = file.readlines()
                        for line in lines:
                            lineList = line.strip().split(',')
                            if lineList[1].strip() == name:
                                exists = True
                        if not exists:
                            print("\nThe Student Does Not Exist \n")
                matches = False
                while not matches:
                    TP_No = tp_validation("Grades.txt")
                    for line in lines:
                        lineList = line.strip().split(',')
                        if lineList[1].strip() == name and lineList[0].strip() == TP_No:
                            print(f"\n {name}'s TRANSCRIPT \n".upper() + "Module Code, Module Name, Lecturer's Name, TP Number, Overall Percentage, Grade")
                            view_specific_data("Grades.txt",3, TP_No)
                            print("\nModule Code, Module Name, Lecturer's Name, TP Number, Overall Percentage, Attendance")
                            view_specific_data("Attendance.txt", 3, TP_No)
                            matches = True
                    if not matches:
                        print("The TP Number Entered Doesn't Match The Students' Name")
            elif choice == 5:
                print('\n-- View Student Information --\n')
                view_data("Student Master File.txt")
            elif choice == 6:
                print('Logging Out...\n')
                break
    elif choice == 5:#------------------------------------------------------------------------------------------------------- ACCOUNTANT Code
        startup("accountant_credentials.txt")
        while True:
            choice =int(input('\n--  Accountant Menu  -- \n'+"Would you like to \n" + "1.Record Tuition Fees \n" + "2.View Outstanding Fees \n" +"3.Update Payment Records \n" +"4.Issue Fee Receipts \n" +"5.View Financial Summary \n" +"6.Exit \n"  "Enter your choice: "))
            if choice == 1:
                print('\n-- Record Tuition Fees --\n')
                TP_No = tp_validation("Student Master File.txt")
                with open("Personal Information - Students.txt", "r") as file:
                    lines = file.readlines()
                    for line in lines:
                        lineList = line.strip().split(',')
                        if lineList[0].strip() == TP_No:
                            Name = lineList[1]
                Fees = int(input("Please Enter The Fee Amount: "))
                Status = input("Please Enter The Payment Status: ").title()
                if Status == "Paid":
                    Date = datetime.date.today()
                    Outstanding = 0
                    SD = [TP_No, Name, Fees, Status, Date, Outstanding]
                    Add_data("Payment Information.txt", SD)
                elif Status == "Unpaid":
                    Date = datetime.date.today()
                    Outstanding = Fees
                    SD = [TP_No, Name, Fees, Status, Date, Outstanding]
                    Add_data("Payment Information.txt", SD)
                else:
                    print("Invalid Input")
            elif choice== 2:
                print('\n-- View Outstanding Fees --\n')
                view_specific_data("Payment Information.txt", 3, "Unpaid")
            elif choice == 3:
                print('\n-- Update Payment Records --\n')
                update_Data("Payment Information.txt")
            elif choice == 4:
                print('\n-- Issue Fee Receipts --\n')
                print("Who would you like to issue a receipt for ")
                tp_No = tp_validation("Payment Information.txt")
                print("RECEIPT "+ "\n TP Number, Student Name, Fees, Payment Status, Date, Outstanding Fees")
                view_specific_data("Payment Information.txt", 0, tp_No)
                print("\n")
            elif choice == 5:
                print('\n-- View Financial Summary --\n')
                total = 0
                print("\nThe Following Records Are The Students Who Have Outstanding Fees \n")
                view_specific_data("Payment Information.txt",3,"Unpaid"  )
                with open("Payment Information.txt", 'r') as file:
                    raw_data = file.readlines()
                for line in raw_data:
                    lineList = line.strip().split(',')
                    if lineList[3].strip() == "Unpaid":
                        total+=int(lineList[5])
                print(f"\nThe Total Amount Of Outstanding Funds Are: {total} \n")
                total = 0
                print("\nThe Following Records Are The Students Who Have Paid Their Fees \n")
                view_specific_data("Payment Information.txt",3,"Paid"  )
                with open("Payment Information.txt", 'r') as file:
                    raw_data = file.readlines()
                for line in raw_data:
                    lineList = line.strip().split(',')
                    if lineList[3].strip() == "Paid":
                        total += int(lineList[2])
                print(f"\nThe Total Amount Of Paid Fees Are: {total} \n")
            elif choice == 6:
                print('Logging Out...\n')
                break
    elif choice == 6:
        print('Exiting...\n')
        Exit = 1
#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------