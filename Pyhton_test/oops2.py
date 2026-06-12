from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass
    @abstractmethod
    def fuel_type(self):
        pass


class Car(Vehicle):
    def start(self):
        print('Car started')

    def stop(self):
        print('Car stopped')

    def fuel_type(self):
        print('Car fuel type')

class Bike(Vehicle):
    def start(self):
        print("Bike started")

    def stop(self):
        print("bike stopped")

    def fuel_type(self):
        print("Bike fuel type")
class Tesla(Vehicle):
    def start(self):
        print("Tesla started")
    def stop(self):
        print("Tesla stopped")
    def fuel_type(self):
        print("Tesla fuel type")



car=Car()
car.start()
car.stop()
car.fuel_type()

bike=Bike()
bike.start()
bike.stop()
bike.fuel_type()

Tesla=Tesla()
Tesla.start()
Tesla.stop()
Tesla.fuel_type()