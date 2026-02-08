#create the class 
class Vehicle:
    #create the __intT__method-variable
    def __init__(self,max_speed,mileage):#self -allow methods to access the class variables
        self.max_speed=max_speed
        self.mileage=mileage
#ask the user for input
max_speed=int(input("Enter the maximum speed:"))
mileage=int(input("Enter the mileage:"))
#create an object assign values to the class
veh_ob=Vehicle(max_speed,mileage)
#display the vars
print("Maximum Speed:",veh_ob.max_speed)
print("Mileage:",veh_ob.mileage)