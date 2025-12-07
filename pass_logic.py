import random
import string  # 1. ASCII CONSTANTS (Pre-made lists of characters)


def generate_password():
    print("--- SECURE PASSWORD GENERATOR ---")

    # 2. Input Validation (Length)
    while True:
        try:
            length = int(input("Enter password length (min 8): "))
            if length < 8:
                print("Too short! Password must be at least 8 characters.")
            else:
                break
        except ValueError:
            print("Please enter a number.")

    # 3. Customization Options
    use_upper = input("Include Uppercase? (y/n): ").lower() == 'y'
    use_digits = input("Include Numbers? (y/n): ").lower() == 'y'
    use_symbols = input("Include Symbols? (y/n): ").lower() == 'y'

    # 4. BUILDING THE CHARACTER POOL (Lists & String Manipulation)
    # Start with lowercase as default
    char_pool = string.ascii_lowercase

    if use_upper:
        char_pool += string.ascii_uppercase
    if use_digits:
        char_pool += string.digits
    if use_symbols:
        char_pool += string.punctuation

    # 5. GENERATION (Random Module)
    # random.choice(pool) picks one char. We do this 'length' times.
    password_list = [random.choice(char_pool) for _ in range(length)]

    # Convert list back to string
    final_password = "".join(password_list)

    print(f"\nGenerated Password:  {final_password}")


# Run logic
generate_password()
