class Factory:
    def __init__(self,material, zips, pokets):
        self.material = material
        self.zips = zips
        self.poket = pokets
    def show(self):
        print(f"Object info : Material- {self.material}, Zips- {self.zips}, Pokets- {self.poket}")

obj1 =Factory("lather",3,3)
obj2 =Factory("wool",5,6)
obj3 =Factory("lather",7,3)
obj4 =Factory("string",6,2)
obj1.show()
obj2.show()
obj3.show()
obj4.show()