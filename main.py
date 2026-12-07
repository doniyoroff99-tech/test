class Animals:
    def __init__(self) -> None:
        pass

    def ovoz(self, ovoz):
        return ovoz
    def taom(self, taom):
        if taom =="Go'sht":
            return "Bu hayvon go'sh yeydi"
        elif taom=="O'simlik":
            return "Bu hayvon o'txo'r"
        elif taom=="Baliq":
            return "Bu hayvon baliq yeydi"

        return "Bu hayvon hozir ro'zada"
    def harakat(self, harakat):
        return harakat
    def yosh(self, yosh):
        if yosh < 1:
            return "Bu hayvon hali yosh"
        elif yosh < 5:
            return "Bu hayvon o'rta yoshli"
        return "Bu hayvon katta yoshli"

it=Animals()
print(it.ovoz("vov-vov"))
print(it.taom("Go'sht"))
print(it.harakat("Yuradi"))
print(it.yosh(3))

kiyik=Animals()
print(kiyik.ovoz("Maa-maa"))
print(kiyik.taom("O'simlik"))
print(kiyik.harakat("yuguradi"))
print(kiyik.yosh(7))

qarga=Animals()
print(qarga.ovoz("Kra-kra"))
print(qarga.taom("Baliq"))
print(qarga.harakat("Uchadi"))
print(qarga.yosh(5))