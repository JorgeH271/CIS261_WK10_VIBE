#Jorge Granados Hernandez
#CIS261
#WK10 VIBE Coding
#Student Grade Calculator Program

import os
from pathlib import Path

# File for storing student records
FILENAME = "student_grades.txt"

class Student:
    """Class to represent a student with test scores and grades"""
    
    def __init__(self, name, student_id, test1, test2, test3):
        self.name = name
        self.id = student_id
        self.test1 = test1
        self.test2 = test2
        self.test3 = test3
        self.average = self.calculate_average()
        self.grade = self.calculate_grade()
    
    def calculate_average(self):
        """Calculate the average of three test scores"""
        return (self.test1 + self.test2 + self.test3) / 3
    
    def calculate_grade(self):
        """Calculate letter grade based on average"""
        if self.average >= 90:
            return 'A'
        elif self.average >= 80:
            return 'B'
        elif self.average >= 70:
            return 'C'
        elif self.average >= 60:
            return 'D'
        else:
            return 'F'
    
    def to_file_format(self):
        """Convert student data to pipe-delimited format"""
        return f"{self.name}|{self.id}|{self.test1:.2f}|{self.test2:.2f}|{self.test3:.2f}|{self.average:.2f}|{self.grade}"
    
    @staticmethod
    def from_file_format(line):
        """Create a Student object from pipe-delimited format"""
        parts = line.strip().split('|')
        if len(parts) == 7:
            name, student_id, test1, test2, test3, average, grade = parts
            student = Student(name, student_id, float(test1), float(test2), float(test3))
            return student
        return None

def load_students():
    """Load student records from file"""
    students = []
    try:
        if Path(FILENAME).exists():
            with open(FILENAME, 'r') as file:
                for line in file:
                    student = Student.from_file_format(line)
                    if student:
                        students.append(student)
            print(f"✓ Loaded {len(students)} student(s) from {FILENAME}")
        else:
            print(f"ℹ No existing records found. Starting with empty list.")
    except IOError as e:
        print(f"✗ Error loading file: {e}")
    return students

def save_students(students):
    """Save student records to file"""
    try:
        with open(FILENAME, 'w') as file:
            for student in students:
                file.write(student.to_file_format() + '\n')
        print(f"✓ Successfully saved {len(students)} student(s) to {FILENAME}")
        return True
    except IOError as e:
        print(f"✗ Error saving file: {e}")
        return False

def add_student(students):
    """Add a new student record"""
    print("\n" + "="*50)
    print("ADD NEW STUDENT")
    print("="*50)
    try:
        name = input("Enter student name: ").strip()
        if not name:
            print("✗ Student name cannot be empty.")
            return
        
        student_id = input("Enter student ID: ").strip()
        if not student_id:
            print("✗ Student ID cannot be empty.")
            return
        
        # Input and validate test scores
        scores = []
        for i in range(1, 4):
            while True:
                try:
                    score = float(input(f"Enter Test {i} score (0-100): "))
                    if 0 <= score <= 100:
                        scores.append(score)
                        break
                    else:
                        print("✗ Score must be between 0 and 100. Try again.")
                except ValueError:
                    print("✗ Invalid input. Please enter a number.")
        
        # Create and add student
        student = Student(name, student_id, scores[0], scores[1], scores[2])
        students.append(student)
        print(f"\n✓ Student '{name}' added successfully!")
        print(f"  Average: {student.average:.2f}, Grade: {student.grade}")
    
    except Exception as e:
        print(f"✗ Error adding student: {e}")

def display_all_students(students):
    """Display all students in a formatted table"""
    print("\n" + "="*100)
    print("ALL STUDENT RECORDS")
    print("="*100)
    
    if not students:
        print("ℹ No students in the system.")
        return
    
    # Print header
    print(f"{'Name':<20} {'Student ID':<15} {'Test 1':<10} {'Test 2':<10} {'Test 3':<10} {'Average':<12} {'Grade':<8}")
    print("-"*100)
    
    # Print each student
    for student in students:
        print(f"{student.name:<20} {student.id:<15} {student.test1:<10.2f} {student.test2:<10.2f} {student.test3:<10.2f} {student.average:<12.2f} {student.grade:<8}")
    
    print("="*100)

def class_statistics(students):
    """Calculate and display class statistics"""
    print("\n" + "="*50)
    print("CLASS STATISTICS")
    print("="*50)
    
    if not students:
        print("ℹ No students in the system.")
        return
    
    averages = [student.average for student in students]
    
    highest = max(averages)
    lowest = min(averages)
    class_avg = sum(averages) / len(averages)
    
    # Find students with highest and lowest averages
    top_student = next(s for s in students if s.average == highest)
    bottom_student = next(s for s in students if s.average == lowest)
    
    print(f"Total Students: {len(students)}")
    print(f"Class Average: {class_avg:.2f}")
    print(f"Highest Average: {highest:.2f} ({top_student.name})")
    print(f"Lowest Average: {lowest:.2f} ({bottom_student.name})")
    print("="*50)

def search_student(students):
    """Search for a student by name (case-insensitive)"""
    print("\n" + "="*50)
    print("SEARCH FOR STUDENT")
    print("="*50)
    
    search_name = input("Enter student name to search: ").strip().lower()
    
    if not search_name:
        print("✗ Search term cannot be empty.")
        return
    
    found_students = [s for s in students if search_name in s.name.lower()]
    
    if not found_students:
        print(f"✗ No students found matching '{search_name}'.")
        return
    
    print(f"\n✓ Found {len(found_students)} student(s):")
    print("-"*85)
    print(f"{'Name':<20} {'Student ID':<15} {'Test 1':<10} {'Test 2':<10} {'Test 3':<10} {'Average':<12} {'Grade':<8}")
    print("-"*85)
    
    for student in found_students:
        print(f"{student.name:<20} {student.id:<15} {student.test1:<10.2f} {student.test2:<10.2f} {student.test3:<10.2f} {student.average:<12.2f} {student.grade:<8}")
    
    print("-"*85)

def display_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("STUDENT GRADE CALCULATOR")
    print("="*50)
    print("1. Add New Student")
    print("2. Display All Students")
    print("3. View Class Statistics")
    print("4. Search Student by Name")
    print("5. Save and Exit (ESC)")
    print("="*50)

def main():
    """Main program function"""
    print("\n" + "="*50)
    print("WELCOME TO STUDENT GRADE CALCULATOR")
    print("="*50)
    
    # Load existing students from file
    students = load_students()
    
    while True:
        display_menu()
        choice = input("Select an option (1-5) or press ESC to exit: ").strip().upper()
        
        if choice == '\x1b' or choice == 'ESC' or choice == '5':
            print("\n" + "="*50)
            print("SAVING RECORDS...")
            save_students(students)
            print("✓ Program terminated. Goodbye!")
            print("="*50)
            break
        elif choice == '1':
            add_student(students)
        elif choice == '2':
            display_all_students(students)
        elif choice == '3':
            class_statistics(students)
        elif choice == '4':
            search_student(students)
        else:
            print("✗ Invalid option. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
