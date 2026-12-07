# class va objekt
class Talaba:
# classning ichida metodlar 3turga bo'linadi
# 1-turi STATIC METHOD : self bilan cls bo'lmasa statik bo'ladi


    # def school(name, age):
    #     return name

# 2-turi CLASS METHOD ( @classmethod ): self bilan cls bo'lsa class method bo'ladi

    # def matndan(cls, satr):
    #     ism, ball = satr.split("-")
    #     return ism, ball

# 3-turi INSTANCE METHOD : self bilan bo'lsa instance method bo'ladi

    # def test(self):
    #     pass

# ATREIBUTE (xususiyatlar) : classning ichida metodlar bilan birga atributlar ham bo'ladi

       
 # Instance atributlar : self bilan bo'lsa instance atribut bo'ladi
    
    def __init__(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh
    def get_name(self):
        return self.ism

javlon = Talaba("Javlon", 14)
print(javlon.get_name())
jamshid = Talaba("Jamshid", 16)
print(jamshid.get_name())

# a=Talaba("Ali", 25)
# print(a.school())
# print(a.matndan("Ali-90"))