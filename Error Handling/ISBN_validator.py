
def calculate_check_digit_10(isbn):
    total = sum(int(digit) * weight for digit, weight in zip(isbn, range(10, 1, -1)))
    remainder = 11 - (total % 11)

    if remainder == 10:
        return "X"
    elif remainder == 11:
        return "0"
    return str(remainder)


def calculate_check_digit_13(isbn):
    total = sum(
        int(digit) * (1 if index % 2 == 0 else 3)
        for index, digit in enumerate(isbn)
    )
    return str((10 - total % 10) % 10)


def validate_isbn(isbn, length):
    if length == 10:
        if len(isbn) != 10:
            print("ISBN-10 code should be 10 digits long.")
            return

        main_digits = isbn[:9]
        given_check_digit = isbn[9]

        try:
            if not main_digits.isdigit():
                raise ValueError

            expected_check_digit = calculate_check_digit_10(main_digits)

        except ValueError:
            print("Invalid character was found.")
            return

    elif length == 13:
        if len(isbn) != 13:
            print("ISBN-13 code should be 13 digits long.")
            return

        main_digits = isbn[:12]
        given_check_digit = isbn[12]

        try:
            if not main_digits.isdigit():
                raise ValueError

            expected_check_digit = calculate_check_digit_13(main_digits)

        except ValueError:
            print("Invalid character was found.")
            return

    else:
        print("Length should be 10 or 13.")
        return

    if given_check_digit == expected_check_digit:
        print("Valid ISBN Code.")
    else:
        print("Invalid ISBN Code.")


def main():
    user_input = input("Enter ISBN and length: ")

    try:
        isbn, length = user_input.split(",")
    except ValueError:
        print("Enter comma-separated values.")
        return

    try:
        length = int(length)
    except ValueError:
        print("Length must be a number.")
        return

    validate_isbn(isbn, length)


# main()
