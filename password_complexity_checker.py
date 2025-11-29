import string

def score_password(password):
    score = 0
    if len(password) < 8:
        score += 1
    if len(password) >= 16:
        score += 4
    if password.islower():
        score += 1
    if password.isupper():
        score += 1
    if password.isalnum():
        score += 1
    if any(c in password for c in string.punctuation):
        score += 4

    return score

def password_strength(score):
    if score == 0:
        return "Very weak"
    elif score == 1 or score == 2:
        return "Weak"
    elif score == 3 or score == 4:
        return "Moderate"
    elif score == 5 or score == 6:
        return "Strong"
    elif score == 7 or score == 8:
        return "Very strong"

def main():
    while True:
        password = input("Enter a password: ")
        score = score_password(password)
        strength = password_strength(score)
        print(f"Password score: {score}")
        print(f"Password strength: {strength}")

if __name__ == "__main__":
    main()
    