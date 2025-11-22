class shipment:
    def __init__(self,length,width,height):
        self.length=length
        self.width=width
        self.height=height
    def volume(self):
        return self.length*self.width*self.height
    def total_weight(self):
        weight=50
        return self.volume()*weight
 
    def show(self):
        print(f"{self.length}\n {self.width}\n{self.height} ")
        print(self.volume())
        print(f"{self.total_weight()}")


obj=shipment(5,4,6)
obj.show()
