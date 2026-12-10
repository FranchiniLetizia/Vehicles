import csv
import os
class Vehicle:
    """A group of vehicles of the same area and Euro standard."""
    def __init__(self, area, euro_standard, count):
        self._area = area
        self._euro_standard = euro_standard
        self._count = count
    
    def get_area(self):
        return self._area
    def get_euro_standard(self):
        return self._euro_standard
    def get_count(self):
        return self._count

    def set_area(self,area):
        self._area = area
    def set_euro_standard(self, euro_standard):
        self._euro_standard = euro_standard
    def set_count(self, count):
        self._count = count

class Moto(Vehicle):
    """Motorcycles, with their engine size (FASCIA)."""
    def __init__(self, area, euro_standard, count, engine_size):
        super().__init__(area, euro_standard, count)
        self._engine_size = engine_size

    def get_engine_size(self):
        return self._engine_size

    def set_engine_size(self, engine_size):
        self._engine_size = engine_size

    def __str__(self):
        return (f"Count: {self._count}, Type: Moto, Area: {self._area}, Engine Size: {self._engine_size}, Euro Std: {self._euro_standard}")
    
class Bus(Vehicle):
    """Buses, with their use type (USO)."""
    def __init__(self, area, euro_standard, count, use_type):
        super().__init__(area, euro_standard, count)
        self._use_type = use_type

    def get_use_type(self):
        return self._use_type

    def set_use_type(self, use_type):
        self._use_type = use_type

    def __str__(self):
        return (f"Count: {self._count}, Type: Bus, Area: {self._area}, Use Type: {self._use_type}, Euro Std: {self._euro_standard}")
    
class FleetRegistry:
    """A collection of Moto and Bus objects"""
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    @classmethod
    def load_from_csv(cls, data_dir="."):
        """Factory method: build a registry from moto.csv and bus.csv in data_dir."""
        registry = cls()
        files = {"moto.csv": Moto, "bus.csv": Bus}

        for file_name, vehicle_class in files.items():
            path = os.path.join(data_dir, file_name)
            with open(path, newline="", encoding="utf-8") as f:
                reader=csv.reader(f)

                header= [column.strip() for column in next(reader)]

                euro_columns=[i for i, column in enumerate(header) if column.startswith("EURO ")]

                for row in reader:
                    area = row[0].strip()
                    category = row[1].strip()
                    for i in euro_columns:
                        value=row[i].strip()
                        if value=="":
                            continue
                        euro_standard = header[i].replace("EURO ", "")
                        vehicle = vehicle_class(area, euro_standard, int(value), category)
                        registry.add_vehicle(vehicle)
        return registry

    def _is_type(self, vehicle, vehicle_type):
        """True if vehicle is of the given type ('moto' or 'bus')."""
        return type(vehicle).__name__.lower() == vehicle_type

    def get_valid_euros(self,vehicle_type):
        """Return the sorted list of Euro standards available for a vehicle type."""
        euros=set()
        for vehicle in self.vehicles:
            if self._is_type(vehicle, vehicle_type):
                euros.add(vehicle.get_euro_standard())
        return sorted(euros)

    def validate_euro(self,vehicle_type, euro_str):
        """True if euro_str is a valid Euro standard for the vehicle type."""
        return euro_str in self.get_valid_euros(vehicle_type)

    def get_top_vehicle_counts_by_euro_limit(self, vehicle_type, top_n, max_euro_standard):
        """Return the top_n vehicles of a type with Euro standard up to max_euro_standard."""
        valid_euros = self.get_valid_euros(vehicle_type)
        max_index = valid_euros.index(max_euro_standard)
        filtered = []
        for vehicle in self.vehicles:
            if not self._is_type(vehicle, vehicle_type):
                continue
            euro_index = valid_euros.index(vehicle.get_euro_standard())
            if euro_index <= max_index:
                filtered.append(vehicle)

        filtered.sort(key=lambda vehicle: vehicle.get_count(), reverse=True)
        return filtered[:top_n]

    