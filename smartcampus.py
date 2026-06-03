import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

students = []

# -----------------------------
# Q1 Student Registration
# -----------------------------


def register_student():
    sid = int(input("Enter Student ID: "))
    name = input("Enter Name: ")
    score = float(input("Enter Score: "))

    if score >= 90:
        grade = "A"
        remark = "Excellent"
    elif score >= 75:
        grade = "B"
        remark = "Very Good"
    elif score >= 60:
        grade = "C"
        remark = "Good"
    elif score >= 40:
        grade = "D"
        remark = "Average"
    else:
        grade = "F"
        remark = "Needs Improvement"

    student = {
        "id": sid,
        "name": name,
        "score": score,
        "grade": grade,
        "remark": remark,
        "courses": []
    }

    students.append(student)

    print("\nStudent Registered Successfully")
    print("Grade:", grade)
    print("Remark:", remark)

# -----------------------------
# Q2 Course Enrollment
# -----------------------------


def enroll_course():
    sid = int(input("Enter Student ID: "))

    for student in students:
        if student["id"] == sid:

            while len(student["courses"]) < 5:

                course = input("Course Name (done to stop): ")

                if course.lower() == "done":
                    break

                credits = int(input("Credits: "))

                if credits <= 0:
                    print("Invalid Credits")
                    continue

                student["courses"].append((course, credits))

            print("Enrollment Completed")
            return

    print("Student Not Found")

# -----------------------------
# Q3 Display Records
# -----------------------------


def display_records():

    if not students:
        print("No Records Found")
        return

    print("\nStudent Records")

    for s in students:
        print("--------------------------------")
        print("ID:", s["id"])
        print("Name:", s["name"])
        print("Score:", s["score"])
        print("Grade:", s["grade"])
        print("Courses:", s["courses"])

# -----------------------------
# Q4 Sorting and Searching
# -----------------------------


def sort_ids():
    ids = [s["id"] for s in students]
    ids.sort()
    print("Sorted IDs:", ids)


def search_student():
    target = int(input("Enter Student ID: "))

    for s in students:
        if s["id"] == target:
            print("Found:", s)
            return

    print("Student Not Found")

# -----------------------------
# Q5 Fee Calculation
# -----------------------------


def calculate_fee():

    tuition = float(input("Tuition Fee: "))
    hostel = float(input("Hostel Fee: "))
    transport = float(input("Transport Fee: "))

    total = tuition + hostel + transport

    print("Total Fee =", total)

# -----------------------------
# Q6 File Handling
# -----------------------------


def save_records():

    with open("student_records.txt", "w") as file:

        file.write("ID,Name,Score,Grade\n")

        for s in students:
            file.write(
                f"{s['id']},{s['name']},{s['score']},{s['grade']}\n"
            )

    print("Records Saved Successfully")


def read_records():

    try:
        with open("student_records.txt", "r") as file:
            print(file.read())

    except FileNotFoundError:
        print("File Not Found")

# -----------------------------
# Q7 Directory Scan
# -----------------------------


def scan_directory():

    path = input("Enter Directory Path: ")

    try:

        if not os.path.exists(path):
            raise FileNotFoundError

        for root, dirs, files in os.walk(path):
            print(root)

            for f in files:
                print("   ", f)

    except FileNotFoundError:
        print("Invalid Directory")

# -----------------------------
# Q8 Performance Analytics
# -----------------------------


def analytics():

    if len(students) == 0:
        print("No Student Data")
        return

    names = [s["name"] for s in students]
    scores = [s["score"] for s in students]

    print("\nAnalytics")
    print("Average =", np.mean(scores))
    print("Highest =", np.max(scores))
    print("Lowest =", np.min(scores))

    plt.bar(names, scores)
    plt.title("Student Performance")
    plt.xlabel("Students")
    plt.ylabel("Scores")
    plt.show()


# -----------------------------
# Main Dashboard
# -----------------------------
while True:

    print("\n===== SMART CAMPUS INFORMATION SYSTEM =====")

    print("1. Register Student")
    print("2. Enroll Course")
    print("3. Display Records")
    print("4. Sort Student IDs")
    print("5. Search Student")
    print("6. Fee Calculation")
    print("7. Save Records")
    print("8. Read Records")
    print("9. Scan Directory")
    print("10. Performance Analytics")
    print("11. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        register_student()

    elif choice == 2:
        enroll_course()

    elif choice == 3:
        display_records()

    elif choice == 4:
        sort_ids()

    elif choice == 5:
        search_student()

    elif choice == 6:
        calculate_fee()

    elif choice == 7:
        save_records()

    elif choice == 8:
        read_records()

    elif choice == 9:
        scan_directory()

    elif choice == 10:
        analytics()

    elif choice == 11:
        print("Exiting...")
        break

    else:
        print("Invalid Choice")
