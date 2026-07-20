# =============================================================================
# Check Writer Program - Stepwise Refinement Assignment
# Author: Trung Dinh
# Course: CSC505 - Principles of Software Development
# Purpose: Convert a numeric dollar amount into check-writing words,
#          designed using three levels of stepwise refinement.
# =============================================================================

# Word lookup lists used by the conversion functions.
ONES_WORDS = [
    "", "one", "two", "three", "four",
    "five", "six", "seven", "eight", "nine"
]

TEEN_WORDS = [
    "ten", "eleven", "twelve", "thirteen", "fourteen",
    "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"
]

TENS_WORDS = [
    "", "", "twenty", "thirty", "forty",
    "fifty", "sixty", "seventy", "eighty", "ninety"
]


# -----------------------------------------------------------------------------
# LEVEL 3 - LOW-LEVEL FUNCTIONS
# The smallest building blocks: convert ones, teens, tens, two-digit,
# and three-digit numbers into English words.
# -----------------------------------------------------------------------------

def convert_ones_digit(number):
    """Convert a single digit from 0 to 9 into its English word."""
    return ONES_WORDS[number]


def convert_teen_number(number):
    """Convert the numbers 10 through 19 into English words."""
    # Teen numbers require separate handling because their names
    # do not follow the normal tens-and-ones pattern.
    return TEEN_WORDS[number - 10]


def convert_tens_digit(number):
    """Convert a tens digit from 2 to 9 into its English word."""
    return TENS_WORDS[number]


def convert_two_digit_number(number):
    """Convert any number from 0 to 99 into English words."""
    if number < 10:
        return convert_ones_digit(number)

    if number < 20:
        return convert_teen_number(number)

    # Join the tens word and ones word with a hyphen when both exist.
    tens_part = convert_tens_digit(number // 10)
    ones_part = convert_ones_digit(number % 10)
    if ones_part == "":
        return tens_part
    return tens_part + "-" + ones_part


def convert_three_digit_number(number):
    """Convert any number from 0 to 999 into English words."""
    hundreds_digit = number // 100
    remainder = number % 100

    words = ""
    if hundreds_digit > 0:
        words = convert_ones_digit(hundreds_digit) + " hundred"

    if remainder > 0:
        if words != "":
            words = words + " "
        words = words + convert_two_digit_number(remainder)

    return words


# -----------------------------------------------------------------------------
# LEVEL 2 - MID-LEVEL FUNCTIONS
# The major logic blocks: split dollars and cents, convert numbers to
# words, and assemble the final check text.
# -----------------------------------------------------------------------------

def split_dollars_and_cents(amount):
    """Split a decimal amount into whole dollars and cents."""
    rounded_amount = round(amount, 2)
    dollars = int(rounded_amount)

    # Calculate the cents and round to avoid floating-point errors.
    cents = int(round((rounded_amount - dollars) * 100))

    return dollars, cents


def convert_number_to_words(number):
    """Convert a whole number from 0 to 999,999 into English words."""
    if number == 0:
        return "zero"

    # Use integer division to find the thousands portion.
    thousands_group = number // 1000
    last_three_digits = number % 1000

    words = ""
    if thousands_group > 0:
        words = convert_three_digit_number(thousands_group) + " thousand"

    if last_three_digits > 0:
        if words != "":
            words = words + " "
        words = words + convert_three_digit_number(last_three_digits)

    return words


def assemble_check_text(dollars, cents):
    """Build the final check sentence from the dollars and cents values."""
    dollars_words = convert_number_to_words(dollars)
    cents_words = convert_number_to_words(cents)

    # Select singular or plural labels.
    dollars_label = "dollar" if dollars == 1 else "dollars"
    cents_label = "cent" if cents == 1 else "cents"

    sentence = dollars_words + " " + dollars_label + \
        " and " + cents_words + " " + cents_label

    # Capitalize only the first letter of the finished sentence.
    return sentence[0].upper() + sentence[1:]


# -----------------------------------------------------------------------------
# LEVEL 1 - HIGH-LEVEL FUNCTION
# The plain-language overview of the whole system:
# "Convert a dollar amount into words in check-writing format."
# -----------------------------------------------------------------------------

def convert_amount_to_check_words(amount):
    """Convert a numeric dollar amount into proper check-writing words."""
    dollars, cents = split_dollars_and_cents(amount)
    return assemble_check_text(dollars, cents)


# -----------------------------------------------------------------------------
# MAIN PROGRAM
# -----------------------------------------------------------------------------

def main():
    """Ask the user for an amount and display it in check-writing words."""
    print("Check Writer Program")
    print("--------------------")

    user_input = input("Enter a dollar amount (for example 123.45): ")

    try:
        amount = float(user_input)
    except ValueError:
        print("That is not a valid number. Please run the program again.")
        return

    if amount < 0:
        print("A check amount cannot be negative.")
        return
    if amount > 999999.99:
        print("This program supports amounts up to 999,999.99.")
        return

    check_words = convert_amount_to_check_words(amount)
    print("Amount in words: " + check_words)


if __name__ == "__main__":
    main()
