# Abstraction in 3D Shape Modeling

# Objective:
# Understand and apply the concept of abstraction in Python using an abstract base class for 3D shapes. You will create different shape classes that implement methods to calculate surface area and volume. The program will randomly generate shape objects and use abstraction to calculate and display their properties.
#
# Requirements:
# Abstract Base Class - Shape3D
# Define an abstract base class named Shape3D using Python’s abc module.
# It should include two abstract methods:
# surface_area() → returns the surface area of the shape.
# volume() → returns the volume of the shape.

from abc import ABC, abstractmethod
import math
import random


class Shape3D(ABC):
    @abstractmethod
    def surface_area(self):
        pass
    @abstractmethod
    def volume(self):
        pass


# 3D Shape Subclasses
# Implement the following subclasses of Shape3D. Each must:
# Implement the surface_area() and volume() methods using appropriate mathematical formulas.
# Provide a constructor for each of the subclasses.

# 1. Sphere
# Surface Area = 4πr²
# Volume = (4/3)πr³

class Sphere(Shape3D):
    def __init__(self, radius):
        self.radius = radius

    def surface_area(self):
        return 4 * math.pi * self.radius ** 2

    def volume(self):
        return (4/3) * math.pi * self.radius ** 3


# 2. Cylinder
# Surface Area = 2πr(r + h)
# Volume = πr²h

class Cylinder(Shape3D):
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height

    def surface_area(self):
        return 2 * math.pi * self.radius * (self.radius + self.height)

    def volume(self):
        return math.pi * self.radius ** 2 * self.height

# 3. Cube
# Surface Area = 6a²
# Volume = a³

class Cube(Shape3D):
    def __init__(self, side):
        self.side = side

    def surface_area(self):
        return 6 * self.side ** 2
    def volume(self):
        return self.side ** 3


#  Generate Random Shape Objects
# Create a list of 10 random Shape3D objects.
# Randomly choose the shape type: Sphere, Cylinder, or Cube.
# Generate random dimensions using Python’s random module:
#
# Radius: 1–10
# Height: 5–20
# Side length: 1–10


shapes = []

for i in range(10):

    shape_type = random.choice([Sphere, Cylinder, Cube])

    if shape_type == Sphere:
        radius = random.randint(1, 10)
        shape = Sphere(radius)

    elif shape_type == Cylinder:
        radius = random.randint(1, 10)
        height = random.randint(5, 20)
        shape = Cylinder(radius, height)

    elif shape_type == Cube:
        side = random.randint(1, 10)
        shape = Cube(side)

    shapes.append(shape)

# 🔹 Output Information
# For each shape in the list:
# Display the name of the shape.
# Display its surface area.
# Display its volume.

# This will demonstrate how abstraction and polymorphism allow treating different shapes through the same abstract interface.

for shape in shapes:
    print("Shape:", type(shape).__name__)
    print(f"Surface Area: {shape.surface_area():.2f}")
    print(f"Volume: {shape.volume():.2f}")
    print("--------------------")


# Display the results of all generated shapes in a formatted table.

# Print the table headings.
print(f"{'Shape':<12} {'Surface Area':<15} {'Volume':<15}")

# Print a separator line underneath the headings.
print("-" * 50)

# Go through each shape object stored in the list.
for shape in shapes:
    # Display the results in aligned columns, rounded to 2 decimal places.
    print(f"{type(shape).__name__:<12} "
          f"{shape.surface_area():<15.2f} "
          f"{shape.volume():<15.2f}")