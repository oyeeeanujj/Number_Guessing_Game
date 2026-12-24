import random

class GuessGame:

    def __init__(self):
        self.random_number = None
        self.best_score = {}
        print("Welcome, to Number Guessing Game..")
        
        
    def difficulties_level(self):
        self.DIFFICULTIES = {
            "1": ("Easy", 50, 8),
            "2": ("Medium", 100, 6),
            "3": ("Hard", 500, 8),
            }
        while True:
            choice = input("Select Difficulty Mode...\n1: Easy, 2: Medium, 3: Hard: ").strip()
            if choice in self.DIFFICULTIES:
                return self.DIFFICULTIES[choice]
            print("Please enter 1, 2, or 3.")


    def guessing_game(self):
        self.label, self.limit, self.max_attempts = self.difficulties_level()
        self.random_number = random.randint(0, self.limit)
        attempts = 0

        while attempts < self.max_attempts:
            try:
                guessed_number = int(input("Enter Your Number: "))

                if not 0 <= guessed_number <= self.limit:
                    print(f"Enter a Number Between 0 and {self.limit}.")
                    continue

                attempts += 1

                if guessed_number < self.random_number:
                    print("Your Number is Small")

                elif guessed_number > self.random_number:
                    print("Your Number is Big")

                else:
                    print(f"Congrats! You Won! in {attempts} Attempts" )
                    
                    current_best = self.best_score.get(self.label)
                    if current_best is None or attempts < current_best:
                        self.best_score[self.label] = attempts
                        print(f"New Best Score for {self.label}: {attempts} attempts!")
                    break

            except ValueError:
                print("Please enter a valid whole number!")
        else:
            print(f"You Lose! Try Next Time.. \nDifficulty Mode : {self.label} | Attempts taken: {attempts} | Secret Number : {self.random_number}")

    def play(self):
        while True:
            
            self.guessing_game()

            play_again = input(
                "Do You Wanna Play Again(Y/N):  "
            ).strip().upper()

            if play_again != "Y":
                print("Thanks for Playing our Game")
                break

if __name__ == "__main__":
    game = GuessGame()
    game.play()
