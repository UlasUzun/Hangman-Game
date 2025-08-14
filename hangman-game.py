import random
from collections import Counter

someWords = '''apple banana mango strawberry 
orange grape pineapple apricot lemon coconut watermelon 
cherry papaya berry peach lychee muskmelon'''

someWords = someWords.split(' ')
word = random.choice(someWords)


if __name__ == '__main__':
    print("Guess the word! HINT: word is a name of a fruit")


    for i in word:
        print('_', end = ' ')
        print()


    letterGuessed = ''
    chances = len(word) + 2
    flag = 0


    try:
        while (chances != 0) and flag == 0:
            print()
            chances -= 1

            try:
                guess = str(input("Enter a letter to guess: "))
            except:
                print("Enter only a letter!")
                continue

            if not guess.isalpha():
                print("Enter only a letter from the alphabet! ")
                continue
            elif len(guess) > 1:
                print("Enter only a single letter!")
                continue
            elif guess in letterGuessed:
                print("You have already guessed that letter!")
                continue

            if guess in word:
                k = word.count(guess)
                for _ in range(k):
                    letterGuessed += guess

            for char in word:
                if char in letterGuessed and (Counter(letterGuessed) != Counter(word)):
                    print(char, end = ' ')
                elif (Counter(letterGuessed) == Counter(word)):
                    print(f"The word is {word}")
                    flag = 1
                    print("Congratulations, you won!")
                    #print(letterGuessed)
                    #print(Counter(letterGuessed))
                    break
                    break

                else:
                    print('_', end = ' ')

        if chances <= 0 and (Counter(letterGuessed) != Counter(word)):
            print()
            print("You lost! Try again..")
            print(f"The word was {word}.")

    except KeyboardInterrupt:
        print()
        print("Bye. Try again.")
        exit()