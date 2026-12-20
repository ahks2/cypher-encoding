from art import cypher_logo
print(cypher_logo)
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 
 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def caesar(text,shift,direction):
        new_word =[]

        for word in text:
            if word in alphabet:
                if direction == "encode" :
                    new_word.append(alphabet[(alphabet.index(word) + shift)%26])
                elif direction == "decode" :
                    new_word.append(alphabet[(alphabet.index(word) - shift)%26])
            else :
                new_word.append(word)

        cypher_text = ''.join(new_word)
        print(f'The {direction}d text is {cypher_text}')

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
while True:

    while direction not in ("decode", "encode"):
        direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()

    text = input("Type your text:\n").lower()
    shift = int(input("Type the shift number:\n"))

    caesar(text,shift,direction)

    try_again = input("do you want to try again ?\n").lower()   
    while try_again not in ("yes","no"):                
        try_again = input("this is not a valid input try again\n").lower()


    if try_again == "yes" :
        continue
    elif try_again == "no":
        print("Goodbye")
        break
