class Vehicle:
    def __init__(self, vehicle_engine, vehicle_price, vehicle_speed):
        self.engine = vehicle_engine
        self.price = vehicle_price
        self.speed = vehicle_speed
    def display_properties(self):
        print(self.speed)
        print(self.engine)
        print(self.price)
class Van(Vehicle):
    def __init__(self, vehicle_engine, vehicle_price, vehicle_speed, van_colour, van_height):
        Vehicle.__init__(self, vehicle_engine, vehicle_speed, vehicle_price)
        self.colour = van_colour
        self.height  = van_height

  #  def display_properties(self):
   #     print(self.speed, self.engine, self.price, self.colour, self.height )

Amazon_Van = Van("van engine,", "30 mph,", "£150,000,", "Orange,", "2.3 meters,")
Amazon_Van.display_properties()
        
    