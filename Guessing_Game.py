

secret_word = "walla"

print(
"""
+================================+
| Welcome to my game, mate!      |
| Enter a word.                  |
| and guess what word I've       |
| picked for you.                |
| So, what is the secret word?   |
+================================+
""")

attempts = 0

while True:
    user_guess = input("Enter your guess: ")
    attempts += 1
    
    if user_guess == secret_word:
        
        print(f"Well done, mate! You gussed it in {attempts} attempts.")
        break
    else:
        print("Ha ha! You're stuck in my loop!")