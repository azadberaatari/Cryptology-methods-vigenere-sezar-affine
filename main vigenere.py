import re
import string

alphabets = "abcdefghijklmnopqrstuvwxyz"
def encrypt(p, k):
    c = ""
    kpos = [] # karakterlerin indeksini döndür örneğin: eğer k='d' ise kpos= 3
    for x in k:
        # kpos += alfabe.find(x) #int değerini string olarak değiştirin
        kpos.append(alphabets.find(x))
    i = 0
    for x in p:
      if i == len(kpos):
          i = 0
      pos = alphabets.find(x) + kpos[i] #karakterin numarasını veya indeksini bulun ve tuşuyla kaydırmayı yapın
      print(pos)
      if pos > 25:
          pos = pos-26               # sınırı aşıp aşmadığınızı kontrol edin
      c += alphabets[pos].capitalize()  #çünkü şifreli metinler daima büyük harflerle yazılır
      i +=1
    return c

def decrypt(c, k):
    p = ""
    kpos = []
    for x in k:
        kpos.append(alphabets.find(x))
    i = 0
    for x in c:
      if i == len(kpos):
          i = 0
      pos = alphabets.find(x.lower()) - kpos[i]
      if pos < 0:
          pos = pos + 26
      p += alphabets[pos].lower()
      i +=1
    return p
try:
    print("vigenere cipher'a Hoşgeldiniz.\n\n"
          "Kısa mesaj yalnızca karakter içermeli ve anahtar tek karakterli bir kelime olmalıdır \n"
          "Bir mesajı şifrelemek için 1'e basın \nbir mesajın şifresini çözmek için 2'ye basın")
    choose = input("Seçim: ")
    if choose == '1':
       p = input("plain text'i Gir: ")
       p = p.replace(" ", "")  # bu, mesajda boşluk kalmamasını sağlayacaktır
       if p.isalpha():
           k = input("key'i Gir: ")
           k = k.strip()  # her iki taraftaki beyaz boşlukları kaldırın
           if k.isalpha():
              # print(k)
               c = encrypt(p, k)
               print("cipher text: ", c)

           else:
               print(k)
               print("Geçerli anahtarı girin, anahtar yalnızca tek karakterli bir kelimedir!")
       else:
           print("sadece harflere izin verilir !!")

    elif choose == '2':
        c = input("cipher text'i Gir: ")
        c = c.replace(" ", "")
        if c.isalpha():
            k = input("key'i Gir: ")
            if not k.isalpha():
                print("Geçerli anahtar girin, anahtar yalnızca tek karakterli bir kelimedir!")
            else:
                p = decrypt(c, k)
                print("plain text: ", p)
        else:
            print("yalnızca harflere izin verilir!")

    else:
        print("Lütfen geçerli bir seçim girin!")
except Exception as e:
    print(e)
    exit("Lütfen geçerli bir metin giriniz!")