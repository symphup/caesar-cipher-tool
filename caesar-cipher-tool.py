def is_direction_valid(direction):
    return direction.lower() == "enc" or direction.lower() == "dec"


def is_language_valid(language):
    return language.lower() == "eng" or language.lower() == "rus"


def is_shift_step_valid(shift_step):
    return shift_step.isdigit()


def encryption_or_decryption(direction, language, shift_step):

    if direction.lower() == "enc":
        direction = 1
    elif direction.lower() == "dec":
        direction = -1

    if language.lower() == "eng":
        first_upper_alpha = "A"
        first_lower_alpha = "a"
        alphabet_size = 26
    elif language.lower() == "rus":
        first_upper_alpha = "А"
        first_lower_alpha = "а"
        alphabet_size = 32

    phrase = input("Type in your phrase: ")
    result = ""

    for i in range(len(phrase)):
        if phrase[i].isupper():
            result += chr(
                (ord(phrase[i]) + direction * int(shift_step) - ord(first_upper_alpha))
                % alphabet_size
                + ord(first_upper_alpha)
            )
        elif phrase[i].islower():
            result += chr(
                (ord(phrase[i]) + direction * int(shift_step) - ord(first_lower_alpha))
                % alphabet_size
                + ord(first_lower_alpha)
            )
        else:
            result += phrase[i]

    return result


def play():
    while True:

        direction = input(
            'Choose direction. Type "ENC" for encryption or "DEC" for decryption: '
        )
        while not is_direction_valid(direction):
            direction = input(
                'Please type "ENC" for encryption or "DEC" for decryption: '
            )

        language = input(
            'Choose language. Type "ENG" for English or "RUS" for Russian: '
        )
        while not is_language_valid(language):
            language = input('Please type "ENG" for English or "RUS" for Russian: ')

        shift_step = input(
            "Choose shift step (with a right shift). Type the length of shift step: "
        )
        while not is_shift_step_valid(shift_step):
            shift_step = input("Please type the length of shift step (digit): ")

        print(
            "Your result: ",
            encryption_or_decryption(direction, language, shift_step),
            sep="\n",
        )

        more = input("Try again? Yes: Y, No: N ")
        if more.lower() == "n":
            break


print("Hello! This is a Caesar cipher tool. Let's start!")
play()
