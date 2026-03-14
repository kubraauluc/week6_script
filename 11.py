#14.03.2026 : quiz olduk bu hafta
## selam bu satırları okuyan değerli insan. değerli olup olmadığını bilmiyorum aslında. değer ne zaten diye işin felsefesine
# giresim geldi ama girmiycem. :)
# neyse. bu satırları okuyorsan ya vizeye finale falan çalışıyorsundur ya daaa... ya da'sını bilemedim ve merak ettim
# çalışıyorsan kolay gele

class calculator:
    def __init__(self, num1,num2):
        self.num1 = num1
        self.num2 = num2
        self.memory = []

    def sum(self):
        result = (self.num1) + (self.num2)
        self.memory.append(result)
        print(f"The result is: {result}")

    def multiple(self):
        result = (self.num1) * (self.num2)
        print(f"The result is: {result}")

    # bu kodları yazdıktan sonra şey yaptık: çalıştırıp terminalde b = calculator(2, 4) ## b.memory

    #hoca çarpım tablosunu yazdırın dedi. aşağıdaki kodu ben kendim yazdım. doğru yazmışım, çiçek gibi de çalışıyor
    def tablo(self, number):
        for number2 in range(10):
            print(f"{number} * {number2+1} = {number * (number2+1)} \n")
    ## b = calculator(3,5)
    ## b.tablo(3)
    ## bu iki yorum satırındaki kodu çalıştırdık terminalde. ben bu şekilde yaptığım için böyle çalıştırdım daha doğrusu