
class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def grow(self):
        self.height += 1

    def display(self):
        print(self.name + ": " + str(self.height) + "cm, " + str(self.age) + " days")


class FloweringPlant(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color

    def bloom(self):
        print(self.name + " is blooming beautifully!")

    def display(self):
        base = self.name + ": " + str(self.height) + "cm, " + str(self.age) + " days"
        print(base + ", " + self.color + " flowers (blooming)")


class PrizeFlower(FloweringPlant):
    def __init__(self, name, height, age, color, prize_points):
        super().__init__(name, height, age, color)
        self.prize_points = prize_points

    def display(self):
        base = self.name + ": " + str(self.height) + "cm, " + str(self.age) + " days"
        print(base + ", " + self.color + " flowers (blooming), Prize points: " + str(self.prize_points))


class Garden:
    def __init__(self, owner):
        self.owner = owner
        self.plants = [None]*100
        self.plant_count = 0
        self.total_growth = 0

    def add_plant(self, plant):
        if self.plant_count < 100:
            self.plants[self.plant_count] = plant
            self.plant_count += 1
            print("Added " + plant.name + " to " + self.owner + "'s garden")

    def grow_all(self):
        print(self.owner + " is helping all plants grow...")
        i = 0
        while i < self.plant_count:
            self.plants[i].grow()
            self.total_growth += 1
            i += 1

    def display_plants(self):
        i = 0
        while i < self.plant_count:
            self.plants[i].display()
            i += 1


class GardenStats:
    @staticmethod
    def count_plants(garden):
        count = 0
        i = 0
        while i < 100:
            if garden.plants[i] is not None:
                count += 1
            i += 1
        return count

    @staticmethod
    def count_types(garden):
        regular = 0
        flowering = 0
        prize = 0
        i = 0
        while i < 100:
            plant = garden.plants[i]
            if plant is not None:
                if type(plant) == PrizeFlower:
                    prize += 1
                elif type(plant) == FloweringPlant:
                    flowering += 1
                elif type(plant) == Plant:
                    regular += 1
            i += 1
        return regular, flowering, prize

    @staticmethod
    def validate_heights(garden):
        i = 0
        while i < 100:
            plant = garden.plants[i]
            if plant is not None:
                if plant.height < 0:
                    return False
            i += 1
        return True


class GardenManager:
    total_managers = 0

    def __init__(self):
        self.gardens = [None]*10
        self.garden_count = 0
        GardenManager.total_managers += 1

    def add_garden(self, garden):
        if self.garden_count < 10:
            self.gardens[self.garden_count] = garden
            self.garden_count += 1
            print("Added garden for " + garden.owner)

    def grow_all_gardens(self):
        i = 0
        while i < self.garden_count:
            self.gardens[i].grow_all()
            i += 1

    def print_reports(self):
        i = 0
        while i < self.garden_count:
            garden = self.gardens[i]
            print("\n=== " + garden.owner + "'s Garden Report ===")
            garden.display_plants()
            r = GardenStats.count_plants(garden)
            print("Plants added: " + str(r) + ", Total growth: " + str(garden.total_growth) + "cm")
            reg, flow, prize = GardenStats.count_types(garden)
            print("Plant types: " + str(reg) + " regular, " + str(flow) + " flowering, " + str(prize) + " prize flowers")
            print("Height validation test: " + str(GardenStats.validate_heights(garden)))
            i += 1

    @staticmethod
    def validate_plant_height(height):
        return height >= 0

    @classmethod
    def create_garden_network(cls):
        print("Total GardenManagers created: " + str(cls.total_managers))


if __name__ == "__main__":
    manager = GardenManager()
    alice_garden = Garden("Alice")
    bob_garden = Garden("Bob")

    manager.add_garden(alice_garden)
    manager.add_garden(bob_garden)

    oak = Plant("Oak Tree", 100, 1825)
    rose = FloweringPlant("Rose", 25, 30, "red")
    sunflower = PrizeFlower("Sunflower", 50, 45, "yellow", 10)
    tomato = FloweringPlant("Tomato", 80, 90, "red")

    alice_garden.add_plant(oak)
    alice_garden.add_plant(rose)
    alice_garden.add_plant(sunflower)
    bob_garden.add_plant(tomato)

    manager.grow_all_gardens()

    rose.bloom()
    sunflower.bloom()
    tomato.bloom()

    manager.print_reports()
    GardenManager.create_garden_network()
