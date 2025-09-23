# Trong thuật toán RSA, cho p=17, q=23, e=5. Thực hiện mã hóa thông điệp P="PhamThiHoaiNgoc"

P = "PhamThiHoaiNgoc"
p = 17
q = 23
e = 5

n = p * q
phi = (p - 1) * (q - 1)

def egcd(a, b):
    if b == 0:
        return (a, 1, 0)
    g, x1, y1 = egcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return (g, x, y)

def modinv(a, m):
    g, x, y = egcd(a, m)
    if g != 1:
        raise Exception("Không tồn tại nghịch đảo modular")
    return x % m

d = modinv(e, phi)

print("n =", n)
print("phi(n) =", phi)
print("d =", d)

cipher = [pow(ord(ch), e, n) for ch in P]

print("\nThong diep goc:", P)
print("Ciphertext dang so:", cipher)

