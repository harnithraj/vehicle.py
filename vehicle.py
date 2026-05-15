class BMW:
    
    def __init__(self,fuel_type,max_speed):
        self.fuel_type=fuel_type        
        self.max_speed=max_speed    
    
    def area(self):
        print("The fuel_type for bmw is 91 octane or highr"," and the max speede is 155 mph (250 km/h)")
class FERARI:

    def __init__(self,fueltype,maxspeed):
        self.fueltype=fueltype
        self.maxspeed=maxspeed

    def area(self):
        print("the fueltype for ferrai is preminum fuel"," and the max speede is 401 km/h (249 mph).")
    print(area)


bmw=BMW("91 octane or higher",79)    
bmw.area()
ferari=FERARI("preminum fuel",401)
ferari.area()