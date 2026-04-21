class Hayvon:
    def __init__(self, tur, yosh):
        self.tur = tur
        self.yosh = yosh

    def harakat(self):
        print(f"{self.tur} harakat qilmoqda")

class Qush:
    def __init__(self, patlar_soni, tuyog_soni):
        self.patlar_soni = patlar_soni
        self.tuyog_soni = tuyog_soni

    def uchish(self):
        print("Qush uchmoqda")

class It:
    def __init__(self, jun_soni):
        self.jun_soni = jun_soni

    def haq_haq(self):
        print("It haq haiq qilmoqda")

class ItQush(Hayvon, Qush, It):
    def __init__(self, tur, yosh, patlar_soni, tuyog_soni, jun_soni):
        Hayvon.__init__(self, tur, yosh)
        Qush.__init__(self, patlar_soni, tuyog_soni)
        It.__init__(self, jun_soni)

    def barcha_amallar(self):
        self.harakat()
        self.uchish()
        self.haq_haq()

itqush = ItQush("ItQush", 3, 2, 2, "Qora")
itqush.barcha_amallar()
itqush.harakat()
itqush.uchish()
itqush.haq_haq()
print(itqush.tur)
print(itqush.yosh)
print(itqush.patlar_soni)
print(itqush.tuyog_soni)
print(itqush.jun_soni)
itqush2 = ItQush("ItQush", 4, 4, 4, "Oq")
itqush2.barcha_amallar()
itqush2.harakat()
itqush2.uchish()
itqush2.haq_haq()
print(itqush2.tur)
print(itqush2.yosh)
print(itqush2.patlar_soni)
print(itqush2.tuyog_soni)
print(itqush2.jun_soni)