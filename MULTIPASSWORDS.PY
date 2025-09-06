import random
import string

letters = string.ascii_letters
digits = string.digits
symbols = string.punctuation
all_chars = letters + digits + symbols

def generate_password(length:int) :
    password = [
            random.choice(letters),
            random.choice(digits),
            random.choice(symbols)
        ]
    for _ in range(length -3):
        password.append(random.choice(all_chars))
    random.shuffle(password)
    return ''.join(password)

print(generate_password(10)) #prints a password with 10 characters

num_password = int(input("Enter the number of passwords you wish to be generated: "))
while True:
    try:
        length = int(input("Enter the passwords length(minimum 5): "))
        if length <5 :
            print("Too short!must be at least 5")
            continue
        break
    except ValueError:
        print("Enter a whole number eg 10")
print("\nHere are your passwords:\n")
for i in range(num_password):
    print(generate_password(length))

file_name = input("Enter the filename to save the password (must end with.txt eg job.txt):")
if not file_name.endswith(".txt"):
    raise ValueError("❌make sure your file name ends with a .txt ‼")

with open(file_name, "w") as f:
    for i in range(num_password):
        pwd = generate_password(length)
        print(pwd)
        f.write("\n" + pwd)

print("✅ passwords saved to {file_name}")