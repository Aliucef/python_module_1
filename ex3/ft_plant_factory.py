class Plant():
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

plant_data = [
    ("Rose", 25, 30),
    ("Oak", 200, 365),
    ("Cactus", 5, 90),
    ("Sunflower", 80, 45),
    ("Fern", 15, 120),
]
count = 0
print("=== Plant Factory Output ===")
for data in plant_data:
    plant = Plant(data[0], data[1], data[2])
    count += 1
    print(
        f"Created: {plant.name} ({plant.height}cm, {plant.age} days)"
    )
print("\nTotal plants created:", count)
