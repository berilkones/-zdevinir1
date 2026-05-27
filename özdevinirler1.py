sayi1 = input("Birinci sayiyi giriniz.\n")
sayi2 = input("ikinci sayiyi giriniz.\n")


class TuringMachine:
    def __init__(self,sayi1,sayi2):
        self.tape = sayi1 + "*" + sayi2 + "="
        self.head = 0
        self.state = "q0"
        self.multiplicand = ""
        self.multiplier = ""

    def transition_yazdir(self, eski_state, okunan, yazilan, hareket, yeni_state):
        print(f"({eski_state}, {okunan}) -> ({yeni_state}, {yazilan}, {hareket})")
        print("Bant :", self.tape)

        print("       " + " " * self.head + "^")

        print(f"Head : {self.head}\n")

    def kontrol(self):
        yildiz_sayisi = 0
        esittir_sayisi = 0

        self.head = 0

        self.state = "q1"

        print("Durum:" ,self.state)

        print("girdi kontrol ediliyor...\n")

        while self.head < (len(self.tape)):
            if (self.tape[self.head] == "*"):
                yildiz_sayisi += 1

            elif (self.tape[self.head] == "="):
                esittir_sayisi += 1

            self.transition_yazdir(self.state,self.tape[self.head],self.tape[self.head],"R","q1")
            if self.tape[self.head] not in ["0", "1", "*", "="]:
                print("Lütfen gecerli karakter giriniz!\n")
                self.state = "q_reject"
                print(f"Durum: {self.state}")
                return False
            if (yildiz_sayisi > 1 or esittir_sayisi > 1):
                print("Lütfen gecerli karakter giriniz!\n")
                self.state = "q_reject"
                print(f"Durum: {self.state}")
                return False

            self.head += 1

        self.state = "q2"
        print("Durum:", self.state)
        print("Head bandin basina aliniyor...\n")
        while self.head > 0:
            self.head -= 1
            self.transition_yazdir(self.state,self.tape[self.head],self.tape[self.head],"L","q2")
            

        print("Head bandin başina döndü.\n")
        print("işlem geçerli...\n")
        self.state = "q3"
        return True
    

    def operand_ayirma(self):
        multiplicand = []
        multiplier = []
        
        s= 0

        for self.head in range (len(self.tape)):
            if (self.tape[self.head] != "*"):
                self.transition_yazdir(self.state,self.tape[self.head],self.tape[self.head],"R",self.state)
                multiplicand.append(self.tape[self.head])

            else:
                self.transition_yazdir(self.state,self.tape[self.head],self.tape[self.head],"R","q4")
                multiplicand = ''.join(multiplicand)
                self.multiplicand = multiplicand
                print("Multiplicand:", self.multiplicand)
                print("Multiplicand okundu, multiplier araniyor...\n")
                self.state = "q4"
                s = self.head+1
                break

        for self.head in range(s,len(self.tape)):
            if (self.tape[self.head] != "="):
                self.transition_yazdir(self.state,self.tape[self.head],self.tape[self.head],"R",self.state)
                multiplier.append(self.tape[self.head])

            else:
                self.transition_yazdir(self.state,self.tape[self.head],self.tape[self.head],"L","q5")
                self.state = "q5"
                multiplier = ''.join(multiplier)
                self.multiplier = multiplier
                print("Multiplier:", self.multiplier)
                print("Multiplier okundu,çarpma işlemine geçiliyor...\n")
                self.head -= 1
                break

    def carpma(self):

        self.state = "q5"
        self.head = 0

        bit = ""
        shift = 0
        kaydirilmis = ""
        sonuc = "0"

        for self.head in range(len(self.tape)):
            if (self.tape[(self.head)] != "="):
                self.transition_yazdir(self.state,self.tape[self.head],self.tape[self.head],"R","q5")

            elif (self.tape[self.head] == "="):
                self.transition_yazdir(self.state,self.tape[self.head],self.tape[self.head],"L","q6")
                print("= sembolü bulundu, multiplier operandı taranıyor...\n")
                self.head -= 1
                self.state = "q6"
                break

        while(self.tape[self.head] != "*"):
            self.state = "q6"
            bit = self.tape[self.head]

            if (bit == "0"):
                shift += 1
                self.transition_yazdir(self.state, self.tape[self.head], self.tape[self.head], "L","q7")
                print("Shift artırılıyor.\n")
                self.state = "q7"

            elif(bit == "1"):
                self.state = "q8"
                self.transition_yazdir(self.state, self.tape[self.head], self.tape[self.head], "L","q8")
                print("Kaydırılan değer sonuca ekleniyor.\n")
                self.state = "q9"
                print(f"Multiplicand tarafına dönülüyor. Durum:{self.state}\n")
                kaydirilmis = self.multiplicand + ("0" * shift)
                print(f"kaydırılmış multiplicand: {kaydirilmis}")
                sonuc = self.binary_topla(sonuc,kaydirilmis)
                self.state = "q10"
                print(f"Sonuç güncelleniyor... Durum:{self.state}")
                shift += 1

            self.head -= 1

        self.sonuc = sonuc
        print("Çarpma tamamlandı.\n")
        self.state = "q11"
        print(f"Durum:{self.state}")
        print("Sonuç banda yazdiriliyor.\n")

    def binary_topla(self, a, b):
        a = a[::-1]
        b = b[::-1]

        sonuc = ""
        elde = 0

        max_uzunluk = max(len(a), len(b))

        for i in range(max_uzunluk):

            bit_a = int(a[i]) if i < len(a) else 0
            bit_b = int(b[i]) if i < len(b) else 0

            toplam = bit_a + bit_b + elde

            sonuc = str(toplam % 2) + sonuc
            elde = toplam // 2

        if elde:
            sonuc = "1" + sonuc

        return sonuc


    def banda_yazdirma(self):


        self.state = "q11"
        self.head = len(self.tape)

        for bit in self.sonuc:

            self.tape += bit

            self.transition_yazdir(
                self.state,
                "_",
                bit,
                "R",
                self.state
            )

            self.head += 1

        print("İşlem tamamlandı.\n")

        self.transition_yazdir(
            self.state,
            "_",
            self.sonuc[-1],
            "_",
            "q_accept"
        )

        self.state = "q_accept"
        
    def sonuc_yazdirma(self):
        print("Final Bant:\n")
        print(self.tape)
        print("Binary sonuç:", self.sonuc)
        print("Decimal sonuç:", int(self.sonuc, 2))
        


    





      

            




tm = TuringMachine(sayi1,sayi2)

if tm.kontrol():
    tm.operand_ayirma()
    tm.carpma()
    tm.banda_yazdirma()
    tm.sonuc_yazdirma()

