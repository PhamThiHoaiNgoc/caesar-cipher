# K = 11, Plaintext = "PHAM THI HOAI NGOC"
def caesar_cipher(text, k):
    result = ""
    for char in text:
        if char.isalpha():  
            shift = 65 if char.isupper() else 97 
            result += chr((ord(char) - shift + k) % 26 + shift)
        else:
            result += char  
    return result

k = 11
plaintext = "PHAM THI HOAI NGOC"

ciphertext = caesar_cipher(plaintext, k)
print("Plaintext :", plaintext)
print("Ciphertext:", ciphertext)
