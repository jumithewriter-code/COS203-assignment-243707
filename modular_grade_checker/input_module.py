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
