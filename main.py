class BankHisob:
    def __init__(self, egasi, balans):
        self.egasi = egasi
        self.__balans = balans

    def balansni_kor(self):
        return f"{self.egasi}ning balansi: {self.__balans} so'm"

    def pul_qosh(self, miqdor):
        if miqdor > 0:
            self.__balans += miqdor
            return "Xato: Miqdor musbat bo'lishi kerak!"


hisob = BankHisob("Olim", 1000)
print(hisob.balansni_kor())
print(hisob.pul_qosh(500000))
print(hisob.balansni_kor())
