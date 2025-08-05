import random
x = input("şifre ne?")
sif = "281212"
if x == sif:
    u = input("ismin ne?")

    if u == "Atesbey":

        op = input(
            "hoş geldiniz bişey istermisin iz?(seçenek ler:1resim çiz me uygu lması,2kare oluştrucu,3 zamanlayıcı,4şans oyunu)")
        if op == "1":
            import time
            import turtle

            t = turtle.Turtle()
            t.hideturtle()
            s = turtle.Screen()
            t.shape("turtle")
            renkler = {
                "kırmızı": "red",
                "mavi": "blue",
                "pembe": "pink",
                "siyah": "black",
                "beyaz": "white",
                "turuncu": "orange",
                "yeşil": "green",
                "mor": "purple",
            }

            renk = input("Renk ne olsun? ").lower()

            if renk == "arkaplan rengi olsun":
                arka = renk
            else:
                renk = renkler.get(renk, "black")  # Bilinmeyen renkse 'black' kullan

            time.sleep(2)
            t.speed(10)
            t.shape("turtle")
            t.left(180)
            t.forward(250)
            t.right(90)
            t.forward(250)
            t.pencolor("black")
            if renk == "black":
                t.pencolor("red")
                t.write("ATEŞ BABA'NIN PROJESİ!!!!!")

            t.color(arka)
            t.left(180)
            t.forward(250)
            t.left(90)
            t.forward(250)

            t.color("white", arka)

            while True:
                time.sleep(1)
                x = input("w a s d")
                time.sleep(1)
                if x == "w":
                    ert = input("kalınlık ne olsun?")
                    sayi = input("kaç birim ilerliceksin?")
                    time.sleep(1)
                    renk = input("renk ne olsun?")
                    time.sleep(1)
                    if renk == "kırmızı":
                        renk = "red"
                    if renk == "mavi":
                        renk = "blue"
                    if renk == "pembe":
                        renk = "pink"
                    if renk == "siyah":
                        renk = "black"
                    if renk == "beyaz":
                        renk = "white"
                    if renk == "turuncu":
                        renk = "orange"
                    if renk == "yeşil":
                        renk = "green"
                    if renk == "mor":
                        renk = "purple"
                    if renk == "arkaplan rengi olsun":
                        renk = arka
                    t.color(renk, "black")

                    sayi = int(sayi)
                    t.pensize(ert)
                    t.forward(sayi)

                if x == "a":
                    time.sleep(1)
                    w = input("açınızı girin!")
                    w = int(w)
                    t.right(w)
                if x == "s":
                    time.sleep(1)

                    t.left(180)
                if x == "d":
                    time.sleep(1)
                    r = input("açınızı girin!")
                    r = int(r)
                    t.left(r)
                if x == "e":
                    t.up()
                if x == "g":
                    t.down()


        if op == "2":
            import turtle

            s = turtle.Screen()
            t = turtle.Turtle()
            t.shape("turtle")
            arka = input("arka plan rengi  olsun?")

            if arka == "kırmızı":
                arka = "red"
            if arka == "mavi":
                arka = "blue"
            if arka == "pembe":
                arka = "pink"
            if arka == "siyah":
                arka = "black"
            if arka == "beyaz":
                arka = "white"
            if arka == "turuncu":
                arka = "orange"
            if arka == "yeşil":
                arka = "green"
            if arka == "mor":
                arka = "purple"

            s.bgcolor(arka)
            t.speed(10)

            t.shape("turtle")
            t.left(180)
            t.forward(250)
            t.right(90)
            t.forward(250)
            t.color("black")
            if arka == "black":
                t.color("red")
            t.color(arka)
            t.write("ATEŞ BABA'NIN PROJESİ!!!!!")
            t.left(180)
            t.forward(250)
            t.left(90)
            t.forward(250)
            t.color(arka, "black")

            while True:

                a = input(" renk ne olsun?")
                if a == "kırmızı":
                    a = "red"
                if a == "mavi":
                    a = "blue"
                if a == "pembe":
                    a = "pink"
                if a == "siyah":
                    a = "black"
                if a == "beyaz":
                    a = "white"
                if a == "turuncu":
                    a = "orange"
                if a == "yeşil":
                    a = "green"
                if a == "mor":
                    a = "purple"
                x = input("dikdört genin eni kaç olsun?")
                t.color(a)
                x = int(x)
                y = input("boyu kaç olsun?")
                y = int(y)
                x = x * 10
                y = y * 10

                t.forward(y)
                t.left(90)
                t.forward(x)
                t.left(90)
                t.forward(y)
                t.left(90)
                t.forward(x)
                t.left(90)
                if x == y:
                    print("bir kare çizdirdiniz!")
                else:
                    print("kare çizmediniz!(:")

        if op == "3":
            import time

            time.time()
            x = int(input("kaç dakika bekleye ceksin?"))
            x = x * 60
            time.sleep(x)
            while True:
                import winsound

                winsound.Beep(500, 500)
        if op == "4":
            import random

            while True:
                print("hadi sayı bilmece oynayalım!")

                x = int(input("10 la 1 arasında bir sayı tut!"))

                t = 5
                u = 1

                if x == random.randint(0, 10):
                    print("sayıyı bildin!")

                else:
                    print("sayı yalnıs!")
        # Bir metin oyunu oluşturun!

        if op == "5":

            print("Metin oyunu başlatılıyor")

            doors = int(
                input("3 kapı görüyorsunuz, seçmek istediğiniz kapıyı belirmek için bir numara yazın. 1/2/3 "))

            if doors == 1:
                print("ilk kapıyı açtığınızda bir ejderha göreceksiniz")

            elif doors == 2:

                print("ikinci kapıyı açtığınızda bir bir hazine sandığı bulacaksınız")
        if op == "6":
            point = 0
            x = input("herobrine efsanesi hangi sürümde çıkmıştır?,1=1.8,2=1.0,3=1.12")
            if x == "2":
                point += 1
            x = input("mine craft ın en eski anarşi sunucu nedir?1=2bt2,2=bloks mc")
            if x == "1":
                point += 1
            x = input("minecraft ın en çok oynanan sunucusu nedir?1=mineberry,2=Hypixel")
            if x == "2":
                point += 1

            x = input("warden hangi sürümde vadedilmiştir?")
            if x == 1.17:
                point += 1

            x = input("minecraft 2 (hytale ı hangi şirketin studyosu iptal etmiştir?)")
            if x == "riot games" or "Riot Games":
                point += 1
        if op == "7":
            i = 0
            import random

            while i < 3:
                i = i + 1
                x = random.randint(1, 3)
                if x == 1:
                    x = "taş"
                elif x == 2:
                    x = "kağıt"
                elif x == 3:
                    x = "makas"
                we = input("1 / 2 / 3(taş / kağıt / makas)")
                if we == 1:
                    we = "taş"
                elif we == 2:
                    we = "kağıt"
                elif we == 3:
                    we = "makas"
                print(f"rakibin {"x"} seçti")
                if we == x:
                    print("berabere")
                if we == "taş" and x == "makas":
                    print("kazandın!")
                if we == "makas" and x == "kağıt":
                    print("kazandın!")
                if we == "kağıt" and x == "taş":
                    print("kazandın!")

    if op == "8":
        print("korku oyunu başladı")

        import time

        for po in range(1,3):
            print(po , " canın gitti " ,2 - po, " canın kaldı")
            you = input("nasılsın?")

            print("birazdan daha kötü olacak sın(:")
            you0 = input("nasılsın?")
            if you == you0:
                print("gel birlikte bir oyun oynayalım")
                tye = input("ne oynayalım ? ebelemecemi yok sa ruletmi?")
                if tye == "ebelemce":
                    print("!ebe benim!")
                    print("{koşuyorsun}")
                    print("öldün")
                    time.sleep(3)
                if tye == "rulet":
                    yut = random.randint(0, 1)
                    if yut == 0:
                        print("hayyatta kaldın şimdi ebelemce zamanı!")
                        print("!ebe benim!")
                        print("{koşuyorsun}")
                        time.sleep(3)
                        print("öldün")
                        print(
                            "{gözün karardı gri odunlu bir ağacınyanına ışınlandın etraf korku dolu  bir orman beyaz yüzlü simsiyha gözleri olan bir yaratık gördün kolları uzun ve ince bedeni bir okadar kemikli ve dengesiz gözüküyor}")
            elif you != you0:
                print("o zaman seni iyi yapalım")
                print("oyun bitti🤗")