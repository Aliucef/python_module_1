class Plant():
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age


class GrowingPlant(Plant):
    def grow(self):
        self.height += 2

    def age_one_day(self):
        self.age += 1

    def growth_amount(self):
        return self.height - self.initial_height

    def get_info(self):
        return (
            f"{self.name}: {self.height}cm, "
            f"{self.age} days old "
        )

    def get_height(self):
        return (f"Growth this week: +{self.growth_amount()}cm")

plants = [
    GrowingPlant("Rose", 25, 30),
    GrowingPlant("Sunflower", 80, 45),
    GrowingPlant("Cactus", 15, 120),
]

for p in plants:
    p.initial_height = p.height

print("=== Day 1 ===")
for p in plants:
    print(p.get_info())

for _ in range(7):
    for p in plants:
        p.grow()
        p.age_one_day()

print("=== Day 7 ===")
for p in plants:
    print(p.get_info())
    print(p.get_height())
