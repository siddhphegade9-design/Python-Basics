# Assignment 10: Student Performance Management using File Handling
FILE = "students.txt"

def create_file():
    n = int(input("Enter number of students: "))
    f = open(FILE, "w")                      # write mode
    for i in range(n):
        roll = input("Roll no: ")
        name = input("Name: ")
        marks = input("Marks: ")
        f.write(roll + "," + name + "," + marks + "\n")
    f.close()
    print("Records saved to", FILE)

def read_records():
    records = []
    f = open(FILE, "r")                      # read mode
    for line in f:
        line = line.strip()
        if line != "":
            roll, name, marks = line.split(",")
            records.append({"roll": roll, "name": name, "marks": int(marks)})
    f.close()
    return records

def search_student():
    roll = input("Enter roll number to search: ")
    for s in read_records():
        if s["roll"] == roll:
            print("Found ->", s["roll"], s["name"], s["marks"])
            return
    print("Student with roll number", roll, "not found.")

def merit_list():
    records = read_records()
    records.sort(key=lambda s: s["marks"], reverse=True)   # descending
    print("\n---------- MERIT LIST ----------")
    print("Rank  Roll  Name          Marks")
    for i, s in enumerate(records, 1):
        print(f"{i:<5} {s['roll']:<5} {s['name']:<13} {s['marks']}")
    return records

def update_student():
    roll = input("Enter roll number to update: ")
    records = read_records()
    found = False
    for s in records:
        if s["roll"] == roll:
            s["marks"] = int(input("Enter new marks: "))
            found = True
    if found:
        f = open(FILE, "w")                  # rewrite the whole file
        for s in records:
            f.write(s["roll"] + "," + s["name"] + "," + str(s["marks"]) + "\n")
        f.close()
        print("Record updated in file.")
    else:
        print("Roll number not found.")

def show_extremes():
    records = read_records()
    top = max(records, key=lambda s: s["marks"])
    low = min(records, key=lambda s: s["marks"])
    print("Highest scorer:", top["name"], "-", top["marks"])
    print("Lowest scorer :", low["name"], "-", low["marks"])
    records.sort(key=lambda s: s["marks"], reverse=True)
    print("Top three students:")
    for s in records[:3]:
        print("  ", s["name"], "-", s["marks"])

while True:
    print("\n1.Create  2.Search  3.Merit List  4.Update  5.Highest/Lowest/Top 3  6.Exit")
    ch = input("Enter choice: ")
    if ch == "1": create_file()
    elif ch == "2": search_student()
    elif ch == "3": merit_list()
    elif ch == "4": update_student()
    elif ch == "5": show_extremes()
    elif ch == "6":
        print("Thank you!")
        break
    else: print("Invalid choice")