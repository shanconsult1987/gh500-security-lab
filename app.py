
"""
Citizen Service Tracker
GH-500 CodeQL demonstration application.
"""

def calculate_expression(expression):
    # Intentionally insecure for the CodeQL demonstration.
    result = eval(expression)
    return result


def execute_user_command(user_input):
    # Another intentionally insecure example.
    return eval(user_input)


def safe_calculate(first_number, second_number):
    return first_number + second_number


def get_citizen_request():
    return {
        "citizen": "Rahul",
        "service": "Driving Licence Renewal",
        "status": "Pending"
    }


if __name__ == "__main__":
    print(calculate_expression("10 + 20"))
    print(safe_calculate(10, 20))
    print(get_citizen_request())
