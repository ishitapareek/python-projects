def calculateModInverse(a, m):
    a = a % m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None 


def affineEncrypt(text, a, b):
    result = ""
    for char in text:
        if char.isalpha():
            x = ord(char) - 65  
            y = (a * x + b) % 26
            result += chr(y + 65)
        else:
            result += char  
    return result
 

def affineDecrypt(cipher, a, b):
    result = ""
    invA = calculateModInverse(a, 26)
    if invA is None:
        print(f"No modular inverse for a = {a} under mod 26. 'a' must be coprime with 26.")
        return

    for char in cipher:
        if char.isalpha():
            y = ord(char) - 65
            x = (invA * (y - b)) % 26
            result += chr(x + 65)
        else:
            result += char
    return result


def bruteForceAffine(ciphertext):
    possibleA_Values = []
    for a in range(1, 26):
        if calculateModInverse(a, 26) is not None:
            possibleA_Values.append(a)

    for a in possibleA_Values:
        for b in range(26):
            decrypted = affineDecrypt(ciphertext, a, b)
            print(f"a = {a}, b = {b} -> {decrypted}")




print("1. Encrypt Text")
print("2. Decrypt Text")
print("3. Brute-force Cryptanalysis")
choice = input("Select an option (1/2/3): ").strip()


if choice == '1':
    plaintext = input("Enter plaintext: ").upper()
    a = int(input("Enter key 'a' (must be coprime with 26): "))
    b = int(input("Enter key 'b': "))

    if calculateModInverse(a, 26) is None:
        print("Error: 'a' is not coprime with 26. Choose another 'a'.")
    else:
        cipher = affineEncrypt(plaintext, a, b)
        print(f"Encrypted Ciphertext: {cipher}")


elif choice == '2':
    cipher = input("Enter ciphertext: ").upper()
    a = int(input("Enter key 'a': "))
    b = int(input("Enter key 'b': "))

    plain = affineDecrypt(cipher, a, b)
    print(f"Decrypted Plaintext: {plain}")


elif choice == '3':
    cipher = input("Enter ciphertext for brute-force attack: ").upper()
    bruteForceAffine(cipher)


else:
    print("Invalid option. Please select 1, 2, or 3.")





