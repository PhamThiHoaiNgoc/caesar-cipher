def encrypt(text, k):
    result = ""
    for ch in text:
        if 'A' <= ch <= 'Z':
            pos = ord(ch) - 65        
            new_pos = (pos + k) % 26    
            result += chr(new_pos + 65)

        elif 'a' <= ch <= 'z':
            pos = ord(ch) - 97         
            new_pos = (pos + k) % 26
            result += chr(new_pos + 97)

        else:
            result += ch
    return result

plaintext = "Pham Thi Hoai Ngoc"  
k = 11                            
cipher = encrypt(plaintext, k)    

print("Plaintext :", plaintext)
print("Key (k)   :", k)
print("Ciphertext:", cipher)
