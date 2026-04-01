# Validators for positive numbers
def validate_positive_num(num):
    """Ensure the number is not negative."""
    if num < 0:
        raise ValueError("Value must be positive")


# Validators for input range
def validate_input_range(num, max_value):
    """Ensure the number doesn't exceed max_value."""
    if num > max_value:
        raise ValueError(f"Please choose between 0 and {max_value}")


# App menu validators
def validate_menu_choice(num):
    """Validate menu choice is positive and within range."""
    validate_positive_num(num)
    validate_input_range(num, 6)


# Data validators
def validate_empty_data(data, data_name):
    """Ensure data is not empty."""
    if not data:
        raise ValueError(f"No {data_name} available! Create a new {data_name}!")


def validate_empty_input(**data):
    """Ensure all input values are provided."""
    for value in data.values():
        if not value:
            raise ValueError("Input cannot be empty")


def validate_existing_data(data, data_name):
    """Ensure data doesn't already exist."""
    if data:
        raise ValueError(f"{data_name.capitalize()} already exists")