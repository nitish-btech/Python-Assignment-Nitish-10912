import string

# Question: Text Forensics & Password Policy Auditor
# Name: Nitish Kumar
# Roll Number: 10912
# Unit: 1
# Question Number: 1.2

COMMON_PASSWORDS = [
    "password", "123456", "12345678", "qwerty", "abc123",
    "letmein", "admin", "welcome", "iloveyou", "password1"
]


def clean_words(text):
    words = []
    for word in text.lower().split():
        word = word.strip(string.punctuation)
        if word:
            words.append(word)
    return words


def analyse_text(text):
    words = clean_words(text)
    vowels = "aeiou"

    total_chars = len(text)
    chars_no_space = len(text.replace(" ", ""))
    letters = sum(1 for ch in text if ch.isalpha())
    digits = sum(1 for ch in text if ch.isdigit())
    spaces = text.count(" ")
    punctuation = sum(1 for ch in text if ch in string.punctuation)
    vowel_count = sum(1 for ch in text.lower() if ch in vowels)
    consonant_count = letters - vowel_count
    uppercase = sum(1 for ch in text if ch.isupper())
    lowercase = sum(1 for ch in text if ch.islower())
    sentences = sum(text.count(p) for p in ".!?")

    print("\n------ TEXT FORENSICS REPORT ------")
    print(f"Total characters          : {total_chars}")
    print(f"Characters (without space): {chars_no_space}")
    print(f"Letters                   : {letters}")
    print(f"Digits                    : {digits}")
    print(f"Spaces                    : {spaces}")
    print(f"Punctuation marks         : {punctuation}")
    print(f"Vowels / Consonants       : {vowel_count} / {consonant_count}")
    print(f"Uppercase / Lowercase     : {uppercase} / {lowercase}")
    print(f"Words                     : {len(words)}")
    print(f"Sentences (approx.)       : {sentences}")

    if not words:
        print("No words found to analyse further.")
        return

    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    longest = max(words, key=len)
    shortest = min(words, key=len)
    average_length = sum(len(w) for w in words) / len(words)

    print(f"Longest word              : {longest}")
    print(f"Shortest word             : {shortest}")
    print(f"Average word length       : {average_length:.2f}")
    print(f"Unique words              : {len(frequency)}")

    top_words = sorted(
        frequency.items(),
        key=lambda item: item[1],
        reverse=True
    )[:5]

    print("Top 5 frequent words      :", top_words)

    palindromes = sorted({
        w for w in words if len(w) > 1 and w == w[::-1]
    })
    print("Palindrome words          :", palindromes if palindromes else "None")

    letter_freq = {}
    for ch in text.lower():
        if ch.isalpha():
            letter_freq[ch] = letter_freq.get(ch, 0) + 1

    top_letters = sorted(
        letter_freq.items(),
        key=lambda item: item[1],
        reverse=True
    )[:5]

    print("Top 5 letters             :", top_letters)

    groups = {}
    for word in set(words):
        key = "".join(sorted(word))
        groups.setdefault(key, []).append(word)

    anagrams = [sorted(g) for g in groups.values() if len(g) > 1]
    print("Anagram groups            :", anagrams if anagrams else "None")


def check_pair_of_texts():
    first = input("Enter first text : ").strip()
    second = input("Enter second text: ").strip()

    if not first or not second:
        print("Both texts are required.")
        return

    a = sorted(ch for ch in first.lower() if ch.isalpha())
    b = sorted(ch for ch in second.lower() if ch.isalpha())

    print("Anagrams of each other   :", "Yes" if a == b else "No")

    common = set(clean_words(first)) & set(clean_words(second))
    print("Common words             :", sorted(common) if common else "None")


def has_repeated_chars(password, limit=3):
    count = 1

    for i in range(1, len(password)):
        if password[i] == password[i - 1]:
            count += 1
            if count >= limit:
                return True
        else:
            count = 1

    return False


def has_sequence(password, length=4):
    for i in range(len(password) - length + 1):
        chunk = password[i:i + length]

        if all(
            ord(chunk[j + 1]) - ord(chunk[j]) == 1
            for j in range(length - 1)
        ):
            return True

    return False


def audit_password(password):
    rules = [
        ("At least 8 characters", len(password) >= 8),
        ("At least 12 characters (bonus)", len(password) >= 12),
        ("Contains an uppercase letter", any(c.isupper() for c in password)),
        ("Contains a lowercase letter", any(c.islower() for c in password)),
        ("Contains a digit", any(c.isdigit() for c in password)),
        ("Contains a special character", any(c in string.punctuation for c in password)),
        ("Has no spaces", " " not in password),
        ("Is not a common password", password.lower() not in COMMON_PASSWORDS),
        ("No character repeated 3+ times in a row", not has_repeated_chars(password)),
        ("No simple sequence like 'abcd' or '1234'", not has_sequence(password.lower())),
    ]

    passed = [name for name, ok in rules if ok]
    failed = [name for name, ok in rules if not ok]
    score = len(passed) * 10

    return passed, failed, score


def strength_label(score):
    if score >= 90:
        return "VERY STRONG"
    if score >= 70:
        return "STRONG"
    if score >= 50:
        return "MEDIUM"
    return "WEAK"


def password_auditor():
    password = input("Enter a password to audit: ")

    if password == "":
        print("Password cannot be empty.")
        return

    passed, failed, score = audit_password(password)

    print("\n------ PASSWORD AUDIT REPORT ------")
    print("Rules passed:")

    for rule in passed:
        print(" [PASS]", rule)

    if failed:
        print("Rules failed:")
        for rule in failed:
            print(" [FAIL]", rule)

    print(f"Score    : {score}/100")
    print(f"Strength : {strength_label(score)}")


def batch_audit():
    raw = input("Enter passwords separated by commas: ")
    items = [p.strip() for p in raw.split(",") if p.strip()]

    if not items:
        print("No passwords entered.")
        return

    print(f"\n{'Password':<20}{'Score':<8}Strength")
    print("-" * 42)

    for pwd in items:
        _, _, score = audit_password(pwd)
        print(f"{pwd:<20}{score:<8}{strength_label(score)}")


def main():
    print("=" * 50)
    print("TEXT FORENSICS & PASSWORD POLICY AUDITOR")
    print("Nitish Kumar | Roll No. 10912")
    print("=" * 50)

    while True:
        print("\n===== MENU =====")
        print("1. Analyse a text")
        print("2. Compare two texts (anagram / common words)")
        print("3. Audit one password")
        print("4. Audit multiple passwords")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            text = input("Enter your text: ").strip()
            if text:
                analyse_text(text)
            else:
                print("Text cannot be empty.")
        elif choice == "2":
            check_pair_of_texts()
        elif choice == "3":
            password_auditor()
        elif choice == "4":
            batch_audit()
        elif choice == "0":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()