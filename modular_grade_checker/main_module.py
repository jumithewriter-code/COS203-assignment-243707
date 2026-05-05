# Name: Abimbola Olajumoke Barakat
# Matric Number: 243707
# Course: COS203

import input_module
import logic_module
import output_module

def start_program():
    """Starts the application."""
    print("=== Modular Grade Assessment System ===")
    
    student_marks = input_module.fetch_marks()
    grade = logic_module.compute_grade(student_marks)
    output_module.show_output(student_marks, grade)

if __name__ == "__main__":
    start_program()
