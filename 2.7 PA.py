Python 3.10.5 (tags/v3.10.5:f377153, Jun  6 2022, 16:14:13) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
userName = input("Michael Winstead")
studentId = input("micwin2135")

print("\nHello,", userName + "!")
print("Your Student ID is:", studentId)
print("---\n")

# Predetermined number the user
correctNumber = 5
userGuess = 0
numberOfTries = 0

# Guessing loop
while userGuess != correctNumber:
    userGuess = int(input("Enter a number between 1 and 10: "))
    numberOfTries += 1

    if userGuess > correctNumber:
        print("Your guess is too HIGH.\n")
    elif userGuess < correctNumber:
        print("Your guess is too LOW.\n")
    else:
        print("You guessed correctly!\n")

print("It took you", numberOfTries, "tries to guess the correct number.")
print("---\n")

# While loop
print("Output from the WHILE loop:")
count = 0
incrementValue = correctNumber

while count < 5:
    incrementValue += 1
    print("x incremented by 1 is", incrementValue)
    count += 1

print("---\n")

# For loop: same behavior
print("Output from the FOR loop:")
incrementValue = correctNumber

for i in range(5):  # i = 0 to 4
    incrementValue += 1
    print("x incremented by 1 is", incrementValue)
