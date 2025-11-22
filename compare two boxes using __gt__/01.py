class box:
    def __init__(self,length, width, height):
        self.length=length
        self.width=width
        self.height=height

    def volume(self):
        return self.length*self.width*self.height

    def __gt__(self,obj):
        if self.volume()> obj.volume():
            print(f"the greatest volume is {self.volume()}")
        else:
            print(f"the greatest volume is {obj.volume()}")

o=box(2,5,7)              
p=box(7,8,9)
o>p
p>o