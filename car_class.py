class Car:
    def __init__(self, car_brand, car_speed):
        self.brand = car_brand
        self.speed = car_speed
    def accelerate(self):
        self.speed = self.speed + 10
        print("Vroom! Speed is now", self.speed)
    def brake(self):
        self.speed = self.speed - 10
        print("Screech! Speed is now", self.speed)

Mercedes = Car("mercedes", 40)
Mercedes.accelerate()
Mercedes.accelerate()
Mercedes.accelerate()
Mercedes.brake()
