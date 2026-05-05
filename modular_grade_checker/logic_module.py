# Name: Abimbola Olajumoke Barakat
# Matric Number: 243707
# Course: COS203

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
