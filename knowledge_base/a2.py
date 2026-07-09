import logging

logging.basicConfig(filename="errors.log", level=logging.ERROR, format="%(asctime)s - %(levelname)s - %(message)s")


class InvalidInputError(Exception):
    pass



def get_number():
    user_input = input("Enter a possitive integer (or 'q' to quit):")

    if user_input.lower() == "q":
        raise SystemExit

    if not user_input.isdigit():
        raise InvalidInputError(f"Invalid input: '{user_input}' is not possitive integer")

    return int(user_input)


while True:
    try:
        num = get_number()
        print(f" You entered: {num}"
    
    except InvalidInputError as e:
        logging.error(e)

