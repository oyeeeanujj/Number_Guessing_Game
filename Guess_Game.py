import random

class GuessGame:

    def __init__(self):
        self.RandomNumber = None

    def GuessingGame(self):
        self.RandomNumber = random.randint(0, 100)
        self.Attempts = 0

        while True:
            
            try:
                self.GuessedNumber = int(input("Enter Your Number: "))
                self.Attempts += 1

                if not 0 <= self.GuessedNumber <= 100:
                    print("Enter a Number Between 0 and 100.")

                elif self.GuessedNumber < self.RandomNumber:
                    print("Your Number is Small")

                elif self.GuessedNumber > self.RandomNumber:
                    print("Your Number is Big")

                else:
                    print(f"Congrats! You Won! in {self.Attempts} Attempts.. " )
                    break

            except ValueError:
                print("Please enter a valid whole number!")

    def play(self):
        while True:
                self.GuessingGame()

                PlayAgain = input(
                    "Do You Wanna Play Again(Yes/No):  "
                ).strip().upper()

                if PlayAgain != "YES":
                    print("Thanks for Playing our Game")
                    break


game = GuessGame()
game.play()
