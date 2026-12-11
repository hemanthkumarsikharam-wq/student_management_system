
def validate_name(name):
    if not name.strip():
        raise ValueError("Name cannot be empty")

    if not name.replace(" ", "").isalpha():
        raise ValueError("Name must contain only letters")

    return True


def validate_roll_no(roll_no):
    if not roll_no.isdigit():
        raise ValueError("Roll number must be a number")

    if int(roll_no) <= 0:
        raise ValueError("Roll number must be positive")

    return True


def validate_age(age):
    if not age.isdigit():
        raise ValueError("Age must be a number")

    if not 1 <= int(age) <= 100:
        raise ValueError("Enter a valid age")

    return True


def validate_marks(marks):
    try:
        marks = float(marks)
    except ValueError:
        raise ValueError("Marks must be numeric")

    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100")

    return True
