def validate_password(password):
    errors = []

    if len(password) < 8:
        errors.append("Must contain at least 8 characters")

    has_upper = False
    has_lower = False
    has_digit = False

    for character in password:
        if character.isupper():
            has_upper = True

        if character.islower():
            has_lower = True

        if character.isdigit():
            has_digit = True

    if not has_upper:
        errors.append("Needs an uppercase letter")

    if not has_lower:
        errors.append("Needs a lowercase letter")

    if not has_digit:
        errors.append("Needs a digit")

    if "password" in password.lower():
        errors.append("Contains prohibited word 'password'")

    if " " in password:
        errors.append("Must not contain spaces")

    return errors


samples = [
    "Campus2026",
    "hello",
    "Password123",
    "Good Pass7"
]

print("PASSWORD VALIDATION")

for sample in samples:
    problems = validate_password(sample)

    if len(problems) == 0:
        print(sample, ": VALID")
    else:
        print(sample, ": INVALID")

        for problem in problems:
            print(" -", problem)
