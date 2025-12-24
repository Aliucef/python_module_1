class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def info(self):
        return f"{self.name}: {self.height}cm, {self.age} days"


class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color

    def bloom(self):
        print(f"{self.name} is blooming beautifully!")

    def info(self):
        return f"{self.name} (Flower): {self.height}cm, {self.age} days, {self.color} color"


class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self):
        shade = self.trunk_diameter * 1.56
        print(f"{self.name} provides {int(shade)} square meters of shade")

    def info(self):
        return f"{self.name} (Tree): {self.height}cm, {self.age} days, {self.trunk_diameter}cm diameter"


class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def info(self):
        return (f"{self.name} (Vegetable): {self.height}cm, "
                f"{self.age} days, {self.harvest_season} harvest")

    def nutrition(self):
        print(f"{self.name} is rich in {self.nutritional_value}")

print("=== Garden Plant Types ===")

flower1 = Flower("Rose", 25, 30, "red")
flower2 = Flower("Tulip", 20, 25, "yellow")
tree1 = Tree("Oak", 500, 1825, 50)
tree2 = Tree("Pine", 450, 1600, 40)
veg1 = Vegetable("Tomato", 80, 90, "summer", "vitamin C")
veg2 = Vegetable("Carrot", 40, 70, "spring", "vitamin A")
print(flower1.info())
flower1.bloom()
print(tree1.info())
tree1.produce_shade()
print(veg1.info())
veg1.nutrition()
