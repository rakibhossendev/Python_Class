class Home:
    def __init__(self,window,color,bed,door):
        self.window = window
        self.color = color
        self.bed = bed
        self.door = door

house1 = Home(2,"green",1,1)
house2 = Home(10,"yellow",4,10)
print("House 1",house1.bed)
print("House2", house2.bed)


