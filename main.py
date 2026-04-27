#11-m
class Ovqat:
    def __init__(self, nomi):
        self.nomi = nomi
        
    def tayyorlash(self):
        print("Ovqat tayyorlayapti")
        
    
class Palov(Ovqat):
    def tayyorlash(self):
        super().tayyorlash()
        print("Palov tayyorlanyapti")
        
        
u1 = Ovqat("Palov")
u1.tayyorlash()
