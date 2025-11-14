import random

print("✨ Welcome to the Magic Number Game! ✨")
print("🔮 I am thinking of a secret number between 1 and 20...")
print("💡 You have 3 chances to guess it. Let's go!\n")

secret_number = random.randint(1, 20)

for attempt in range(1, 4):
    guess = int(input(f"🌟 Try {attempt}/3 → What's your guess? "))

    if guess == secret_number:
        print("\n🎉🎉 WOW! You got it! 🎉🎉")
        print("🌈 You are a real number wizard! 🧙‍♀️✨")
        break
    elif guess < secret_number:
        print("⬆️ Too small! Aim higher! 🚀")
    else:
        print("⬇️ Too big! Try a smaller number! 🐭")

# If all attempts are used and still wrong
if guess != secret_number:
    print("\n😢 Oops! No more tries...")
    print(f"🔍 The magic number was: {secret_number}")
    print("💪 Don't worry, you're still awesome! Try again!")
