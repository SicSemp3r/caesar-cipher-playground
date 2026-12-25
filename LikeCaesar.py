print(f"Like Caesar!")
print("Hello, the following is a simple caesar cipher. Please first input your text.")
OG_TEXT = input()
print("Do you wanna cipher or decipher? 1 for cipher, 2 for decipher.")
CHOICE = int(input())

if CHOICE == 1:
    print("Now, input how many times you wanna shift the message.")
    SHIFT = int(input())

    def caesar_says(OG_TEXT, SHIFT):
        result = []
        for char in OG_TEXT:
            if char.isalpha():
                base = ord("A") if char.isupper() else ord("a")
                cypher = (ord(char) - base + SHIFT) % 26 + base
                result.append(chr(cypher))
            else:
                result.append(char)
        return "".join(result)

    print("Caesar writes the following: " + caesar_says(OG_TEXT, SHIFT))

elif CHOICE == 2:
    print("Now, input the key to open the message.")
    SHIFT = int(input())
    
    def caesar_hears(OG_TEXT, SHIFT):
        result = []
        for char in OG_TEXT:
            if char.isalpha():
                base = ord("A") if char.isupper() else ord("a")
                cypher = (ord(char) - base + SHIFT) % 26 + base
                result.append(chr(cypher))
            else:
                result.append(char)
        return "".join(result)
    
    print("Caesar has read the following: " + caesar_hears(OG_TEXT, -SHIFT))

else:
    print("Invalid choice. Please enter 1 for cipher or 2 for decipher.")

