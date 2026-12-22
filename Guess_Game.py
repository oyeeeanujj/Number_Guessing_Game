import random
class GuessGame:

    def __init__(self):
        self.RandomNumber = random.randint(0, 100)

    def GuessingGame(self):

        while True:
            try:
                GuessedNumber = int(input("Enter Your Number: "))

                if GuessedNumber < self.RandomNumber:
                    print("Your Number is Small")

                elif GuessedNumber > self.RandomNumber:
                    print("Your Number is Big")

                else:
                    print("Congrats! You Won!")

                    PlayAgain = input(
                        "If You Wanna Play Again type 'YES' otherwise 'NO': "
                    ).strip().upper()

                    if PlayAgain == "YES":
                        return GuessGame().GuessingGame()
                    else:
                        print("Thanks for Playing our Game")
                        break

            except ValueError:
                print("Please enter a valid whole number!")
                  
game = GuessGame()
game.GuessingGame()
