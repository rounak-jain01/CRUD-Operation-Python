from pathlib import Path
import os



def readFileAndFolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i, item in enumerate(items):
        print(f"{i+1}. {item}")


def createFile():
    try:
        readFileAndFolder()
        print("Welcome to Create a File")
        print("Enter the name of your File with extension: ")
        name = input()
        path = Path(name)
        if not path.exists():
            with open(path, "w") as fs:
                print("Write whatever you want...")
                data = input()
                fs.write(data)
                print(f"Your {name} file is Created Successfully...")
        else:
            print(f"{name} file is Already Exixts...")
    except Exception as err:
        print(f"An error Occured {err}")


def readFile():
    try:
        readFileAndFolder()
        print("Welcome to Read File.")
        print("Enter the name of your file with extension.")
        name = input()
        path = Path(name)
        if path.exists() and path.is_file():
            with open(path,"r") as fs:
                data = fs.read()
                print(f"Your {name} file data is: ")
                print(data)
            print("File Readed Successfully...")
        else:
            print(f"{name} file is not exixts...")
    except Exception as err:
        print(f"An error Occured {err}")


def updateFile():
    try:
        readFileAndFolder()
        print("Enter the name of Your file with extension.")
        name = input()
        path = Path(name)
        if path.exists() and path.is_file():
            print("What kind of updation you want.")
            print("Press 1. for Rename")
            print("Press 2. for Overwriting the data")
            print("Press 3. for Add Data")
            print("Enter Your Choice.")
            choice = int(input())

            if choice == 1:
                print("Enter the New Name for your File.")
                n2 = input("")
                p2 = Path(n2)
                path.rename(p2)
                print("File Rename Successfully...")
            
            if choice == 2:
                print("Enter the Data you want to overwrite.")
                data = input()
                with open(path, "w") as fs:
                    fs.write(data)

                print("File Updated Successfully")

            if choice == 3:
                print("Enter the Data you want to Add.")
                data = input()
                with open(path, "a") as fs:
                    fs.write(" " + data)

                print("Data Addes Successfully")
        else:
            print(f"{name} file is not Exists...")
    except Exception as err:
        print(f"An Error Occured {err}.")


def deleteFile():
    try:
        readFileAndFolder()
        print("Welcome to Delete File.")
        print("Enter the name of your file you want to delete.")
        name = input()
        path = Path(name)
        if path.exists() and path.is_file():
            os.remove(path)
            print(f"{name} is deleted Successfully...")
        else:
            print(f"{name} is not exists...")
    except Exception as err:
        print(f"An error Occured {err}")
        


print("Welcome to CRUD Operations of File")
print("Press 1. For Creating a File")
print("Press 2. For Reading a File")
print("Press 3. For Updating a File")
print("Press 4. For Deleting a File")

check = int(input("Enter Your Choice: "))

if check == 1:
    createFile()

if check == 2:
    readFile()

if check == 3:
    updateFile()

if check == 4:
    deleteFile()