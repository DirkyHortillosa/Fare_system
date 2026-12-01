# CS3 Pair Assessment: Fare System
# Authors: Antonio, Rudwin Evan M.
# Section: 9-Cesuim

from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Abstract base class for every public vehicle."""

    def __init__(self, plate_number, capacity):
        self._plate_number = plate_number
        self._capacity = capacity

    def get_plate_number(self):
        return self._plate_number

    def set_plate_number(self, plate_number):
        self._plate_number = plate_number

    def get_capacity(self):
        return self.__capacity

    def set_capacity(self, capacity):
        if type(capacity) == int and capacity > 0:
            self.__capacity = capacity
        else:
            print("Invalid capacity.")

    @abstractmethod
    def compute_fare(self, distance_km):
        pass

    @abstractmethod
    def describe(self):
        pass


# ===== Jeepney class (Developer A) =====

# ===== Tricycle class (Developer B) =====
class Tricycle(Vehicle):
    def __init__(self, plate_number, capacity, barangay):
        super().__init__(plate_number, capacity)
        self._barangay = barangay


    def get_barangay(self):
        return self._barangay


    def set_barangay(self, barangay):
        self._barangay = barangay


    def compute_fare(self, distance_km):
        if distance_km <= 2:
            fare = 20.00
        else:
            fare = 20.00 + (distance_km - 2) * 5.00
        return round(fare, 2)


    def describe(self):
        return f"Tricycle {self._plate_number} | Barangay: {self._barangay} | Seats: {self._capacity}"


# ===== Test code (Part 6 only) =====
