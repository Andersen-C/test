import random

'''
Number Guessing Game

1. Computer Choose a random number
2. User enter a number
3. If the user's number is too high, then display too high
4. If the user's number is too low, then display too low
5. If the user's number is correct, then display number is correct 
'''

def main():
    while True:
        lowest = 0
        highest = 0
        Input = 0
        choice = 0
        attempt = 0

        print("Number Guessing Game")
        print("How It Works: the computer will choose a number. Your task is to guess the number!")
        print("Want to play [Enter 1 if yes, 2 if no]? ")
        choice = input("Enter Your Choice: ")
        
        if choice == '1':
            lowest = int(input("Enter the Min Number: "))
            highest = int(input("Enter the Max Number: "))
            
            number = random.randint(lowest, highest)
            Input = int(input("Enter Your Guess: "))
            attempt += 1

            while Input != number:
                if Input > number:
                    print("Your number is too high...")
                    Input = int(input("Enter Your Guess: "))
                    attempt += 1
                elif Input < number:
                    print("Your number is too low...")
                    Input = int(input("Enter Your Guess: "))
                    attempt += 1
            
            if Input == number:
                print("You are correct")
                print(f"The number is {number}")
                if attempt == 1:
                    print(f"Your attempt: {attempt} time")
                else:
                    print(f"Your Attempt: {attempt} times")
                    
        elif choice == '2':
            print("See you again...")
            return 

if __name__ == '__main__':
    main()