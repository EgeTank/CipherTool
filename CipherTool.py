import base64
import sys


#  CipherTool Şifreleme-Çözme Programı
#  Caesar | Base64 | ROT-13 | Vigenere | Atbash



# 1. Caesar Cipher
def caesar_encrypt(text: str, shift: int) -> str:
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)
    return ''.join(result)

def caesar_decrypt(text: str, shift: int) -> str:
    return caesar_encrypt(text, -shift)


# 2. Base64
def base64_encrypt(text: str) -> str:
    encoded_bytes = base64.b64encode(text.encode('utf-8'))
    return encoded_bytes.decode('utf-8')

def base64_decrypt(text: str) -> str:
    try:
        decoded_bytes = base64.b64decode(text.encode('utf-8'))
        return decoded_bytes.decode('utf-8')
    except Exception:
        return "HATA: Geçersiz Base64 girdisi."


# 3. ROT-13 
def rot13(text: str) -> str:
    return caesar_encrypt(text, 13)
    # ROT-13 kendi tersi: şifrele == çöz(tersinin tersi = kendisi)


#  4. Vigenere Cipher 
def vigenere_encrypt(text: str, key: str) -> str:
    if not key.isalpha():
        return "HATA: Anahtar sadece harflerden oluşmalı."
    key = key.upper()
    result = []
    key_index = 0
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            shift = ord(key[key_index % len(key)]) - ord('A')
            result.append(chr((ord(ch) - base + shift) % 26 + base))
            key_index += 1
        else:
            result.append(ch)
    return ''.join(result)

def vigenere_decrypt(text: str, key: str) -> str:
    if not key.isalpha():
        return "HATA: Anahtar sadece harflerden oluşmalı."
    key = key.upper()
    result = []
    key_index = 0
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            shift = ord(key[key_index % len(key)]) - ord('A')
            result.append(chr((ord(ch) - base - shift) % 26 + base))
            key_index += 1
        else:
            result.append(ch)
    return ''.join(result)


# 5. Atbash Cipher 
def atbash(text: str) -> str:
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr(base + (25 - (ord(ch) - base))))
        else:
            result.append(ch)
    return ''.join(result)
    # Atbash kendi tersi: şifrele == çöz


#  Menü 
def print_banner():
    print("=" * 50)
    print("        CipherLab — Şifreleme Aracı")
    print("  Caesar | Base64 | ROT-13 | Vigenère | Atbash")
    print("=" * 50)

def print_menu():
    print("\nYöntem seç:")
    print("  1. Caesar Cipher")
    print("  2. Base64")
    print("  3. ROT-13")
    print("  4. Vigenere Cipher")
    print("  5. Atbash Cipher")
    print("  0. Çıkış")

def get_mode():
    print("\nİşlem seç:")
    print("  1. Şifrele")
    print("  2. Çöz")
    mode = input("Seçim (1/2): ").strip()
    return mode

def main():
    print_banner()

    while True:
        print_menu()
        choice = input("\nSeçim: ").strip()

        if choice == '0':
            print("\nGüle güle!")
            sys.exit()

        if choice not in ('1', '2', '3', '4', '5'):
            print("Geçersiz seçim, tekrar dene.")
            continue

        text = input("\nMetni gir: ")

        #  Caesar 
        if choice == '1':
            mode = get_mode()
            try:
                shift = int(input("Kaydırma miktarı (0-25): ").strip())
            except ValueError:
                print("Geçersiz sayı.")
                continue
            if mode == '1':
                result = caesar_encrypt(text, shift)
                label = "Şifreli"
            else:
                result = caesar_decrypt(text, shift)
                label = "Çözülmüş"

        # Base64 
        elif choice == '2':
            mode = get_mode()
            if mode == '1':
                result = base64_encrypt(text)
                label = "Şifreli (Base64)"
            else:
                result = base64_decrypt(text)
                label = "Çözülmüş"

        # ROT-13 
        elif choice == '3':
            result = rot13(text)
            label = "ROT-13 (şifrele = çöz)"

        # Vigenere 
        elif choice == '4':
            mode = get_mode()
            key = input("Anahtar kelime: ").strip()
            if mode == '1':
                result = vigenere_encrypt(text, key)
                label = "Şifreli"
            else:
                result = vigenere_decrypt(text, key)
                label = "Çözülmüş"

        # Atbash 
        elif choice == '5':
            result = atbash(text)
            label = "Atbash (şifrele = çöz)"

        print(f"\n[{label}]: {result}")
        input("\nDevam etmek için Enter'a bas...")


if __name__ == "__main__":
    main()