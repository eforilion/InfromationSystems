from abc import ABC, abstractmethod

class LiveStock(ABC):
    def __init__(self, name ,weight, unique_id):
        self.name = name
        self.weight =  weight
        self.unique_id = unique_id

    @abstractmethod
    def calculate_feed(self):
        pass

    def __str__(self):
        return f"{self.__class__.__name__}: {self.name} (ID: {self.unique_id})"

class Cow(LiveStock):
    base_feed = 5
    def calculate_feed(self):
        return Cow.base_feed + (self.weight*0.05)

class Goat(LiveStock):
    base_feed = 3
    def calculate_feed(self):
        return Goat.base_feed + (self.weight*0.08)


class MilkBath:
    def __init__(self, volume, fat_percentage):
        self.volume = volume
        self.fat_percentage = fat_percentage

    def __str__(self):
        return f"{self.volume}'L milk with {self.fat_percentage} fat percentage"

    def __add__(self, other):
        if not isinstance(other, MilkBath):
            return "Error"
        total_volume = self.volume+other.volume
        total_fat_mass = self.fat_percentage*self.volume + other.fat_percentage*other.volume
        new_fat_mass = total_fat_mass/total_volume
        return MilkBath(total_volume, new_fat_mass)

    def  __gt__(self, other):
        if not isinstance(other, MilkBath):
            return "Error"
        return self.fat_percentage>other.fat_percentage



class QualityTester:
    def __init__(self, fat_threshold):
        self.fat_threshold = fat_threshold

    def  __call__(self, bath):
        if not isinstance(bath, MilkBath):
            raise TypeError("Your object is not part of a class MilkBath")
        if bath.fat_percentage< self.fat_threshold:
            print(f"Bath rejected: fat {bath.fat_percentage}% is below threshold {self.fat_threshold}%")
            return False
        print(f"Bath accepted: {bath.volume}L passed QC")
        return True


class CheeseDepartment:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity

    @staticmethod
    def estimate_yield(milk_liters):
        return milk_liters*0.1


print("Github practice")




















