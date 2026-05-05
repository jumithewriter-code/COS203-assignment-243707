# Name: Abimbola Olajumoke Barakat
# Matric Number: 243707
# Course: COS203

def fetch_marks():
    """Asks for student marks and ensures it is valid."""
    while True:
        try:
            marks = float(input("Please input the student's marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("Error: Marks must be within the 0 to 100 range.")
        except ValueError:
            print("Error: That is not a valid number. Try again.")

def compute_grade(marks):
    """Calculates the final grade based on marks provided."""
    if marks >= 70:
        return 'A'
    if marks >= 60:
        return 'B'
    if marks >= 50:
        return 'C'
    if marks >= 40:
        return 'D'
    if marks >= 30:
        return 'E'
    return 'F'

def show_output(marks, final_grade):
    """Prints the calculated grade to the console."""
    print("\n--- Student Evaluation ---")
    print(f"Marks Attained: {marks}")
    print(f"Awarded Grade: {final_grade}")
    print("--------------------------")

def start_program():
    """Starts the application."""
    print("=== Grade Assessment System ===")
    student_marks = fetch_marks()
    grade = compute_grade(student_marks)
    show_output(student_marks, grade)

if __name__ == "__main__":
    start_program()
