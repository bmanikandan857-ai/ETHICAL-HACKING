text = input("Enter the message: ")
key = int(input("Enter the key (1-25): "))

encrypted = ""

for ch in text:
    if ch.isalpha():
        base = ord('A') if ch.isupper() else ord('a')
        encrypted += chr((ord(ch) - base + key) % 26 + base)
    else:
        encrypted += ch

print("Encrypted message:", encrypted)

decrypted = ""

for ch in encrypted:
    if ch.isalpha():
        base = ord('A') if ch.isupper() else ord('a')
        decrypted += chr((ord(ch) - base - key) % 26 + base)
    else:
        decrypted += ch

print("Decrypted message:", decrypted)