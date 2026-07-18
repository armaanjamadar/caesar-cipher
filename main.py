alphanumerics = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
             'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 
             'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
             'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
             '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

print('''
 ,adPPYba, ,adPPYYba,  ,adPPYba, ,adPPYba, ,adPPYYba, 8b,dPPYba,  
a8"     "" ""     'Y8 a8P_____88 I8[    "" ""     'Y8 88P'   "Y8  
8b         ,adPPPPP88 8PP"""""""  '"Y8ba,  ,adPPPPP88 88          
"8a,   ,aa 88,    ,88 "8b,   ,aa aa    ]8I 88,    ,88 88          
 '"Ybbd8"' '"8bbdP"Y8  '"Ybbd8"' '"YbbdP"' '"8bbdP"Y8 88   
            88             88                                 
           ""             88                                 
                          88                                 
 ,adPPYba, 88 8b,dPPYba,  88,dPPYba,   ,adPPYba, 8b,dPPYba,  
a8"     "" 88 88P'    "8a 88P'    "8a a8P_____88 88P'   "Y8  
8b         88 88       d8 88       88 8PP""""""" 88          
"8a,   ,aa 88 88b,   ,a8" 88       88 "8b,   ,aa 88          
 '"Ybbd8"' 88 88'YbbdP"'  88       88  '"Ybbd8"' 88          
              88                                             
              88         
''')

def encode(text_to_encode):
    encoded_text = ""
    for letter in text_to_encode:
        if letter not in alphanumerics:
            encoded_text += letter
        else:
            index_of_letter = alphanumerics.index(letter)
            encoded_text += alphanumerics[(index_of_letter + shift) % len(alphanumerics)]
    return encoded_text

def decode(text_to_decode):
    decoded_text = ""
    for letter in text_to_decode:
        if letter not in alphanumerics:
            decoded_text += letter
        else:
            index_of_letter = alphanumerics.index(letter)
            decoded_text += alphanumerics[(index_of_letter - shift) % len(alphanumerics)]
    return decoded_text

is_playing = True
while is_playing:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    if direction != 'encode' and direction != 'decode':
        print("Please enter a valid option.")
        break
    text = input("Type your message:\n")
    try:
        shift = int(input("Type the shift number:\n"))
    except ValueError:
        print("Please enter a valid number.")
        break

    if direction == 'encode':
        encoded_result = encode(text)
        print(f"Here's the encoded result: {encoded_result}\n")
    elif direction == 'decode':
        decoded_result = decode(text)
        print(f"Here's the decrypted result: {decoded_result}\n")

    should_continue = input("Type 'yes' if you want to go again. Otherwise type 'no'.\n").lower()
    if should_continue == 'yes':
        print()
        continue
    else:
        print("Goodbye")
        is_playing = False
        break