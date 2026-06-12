class Father:
    def property(self):
        print("Parent property")



class Son(Father):
    def study(self):
        print("Studied")

class Daughter(Father):
    def dance(self):
        print("Daughter's plays dance")

class GrandChild(Son,Daughter):
    def gaming(self):
        print("GrandChild plays gaming")


##Object
s = GrandChild()
s.property()
s.dance()
s.gaming()