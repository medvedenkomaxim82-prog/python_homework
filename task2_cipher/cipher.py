message = input("Введіть повідомлення: ")
key = int(input("Введіть ключ: "))

# Шифрування
encrypted_message = ""
for char in message:
    if char.isalpha():
        shift = ord('a') if char.islower() else ord('A')
        encrypted_message += chr((ord(char) - shift + key) % 26 + shift)
    else:
        encrypted_message += char

print("Зашифроване повідомлення:", encrypted_message)

# Дешифрування
decoded_message = ""
for char in encrypted_message:
    if char.isalpha():
        shift = ord('a') if char.islower() else ord('A')
        decoded_message += chr((ord(char) - shift - key) % 26 + shift)
    else:
        decoded_message += char

print("Декодоване повідомлення:", decoded_message)
