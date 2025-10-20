alphabets = "abcdefghijklmnopqrstuvwxyz"
numberofletters = len(alphabets)
print("*******CEASER CIPHER*******")


def Encrypt(Plain_Text, Key):
    Cipher_Text = ''
    for letter in Plain_Text:
        letter = letter.lower()
        if not letter == ' ':
            Index = alphabets.find(letter)
            if Index == -1:
                Cipher_Text += letter
            else:
                New_Index = Index + key
                if New_Index >= numberofletters:
                    New_Index -= numberofletters
                Cipher_Text += alphabets[New_Index]
    return Cipher_Text


def Decrypt(Cipher_Text, Key):
    Plain_Text = ''
    for letter in Cipher_Text:
        letter = letter.lower()
        if not letter == ' ':
            Index = alphabets.find(letter)
            if Index == -1:
                Plain_Text += letter
            else:
                New_Index = Index + key
                if New_Index < 0:
                    New_Index += numberofletters
                Plain_Text += alphabets[New_Index]
    return Plain_Text


while True:
    user_input = input('''Ne Yapmak İstersin ?
    1.Encryption
    2.Decryption
    3.Çıkmak İçin 0'a Bas ''').upper()

    if user_input == "1":
        print("\n----Düz Metni Şifreli Metne Şifreleme Seçeneğini Seçtiniz.Encryption----\n")
        key = int(input("1 ile 26 Arasındaki Anahtarı Giriniz: "))
        text = input("Şifrelemek İstediğiniz Düz Metni Girin: ")
        Cipher_Text = Encrypt(text, key)
        print(f'Şifrelenmiş Şifre Metniniz: {Cipher_Text}')

    elif user_input == "2":
        print("\n----Şifreli Metnin Şifresini Orijinal Düz Metne Dönüştürme Seçeneğini Seçtiniz,Decryption----\n")
        key = int(input("1 ile 26 Arasındaki Anahtarı Giriniz: "))
        text = input("Şifresini Çözmek İstediğiniz Düz Metni Girin: ")
        Plain_Text = Decrypt(text, key)
        print(f'Şifresi Çözülmüş Düz Metniniz: {Plain_Text}')
    else:
        print("Çıkış Yapılıyor1"".....")
        break
