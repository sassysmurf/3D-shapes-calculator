# 3D Shapes Calculator – Python Abstraction

## 1. Project Overview

This project demonstrates the concept of **abstraction in Python** using an Abstract Base Class (ABC).

The program defines an abstract class called `Shape3D`, which establishes a common interface for different 3D shapes. The subclasses Sphere, Cylinder, and Cube implement the required methods to calculate their surface areas and volumes.

The program randomly generates 10 shape objects and displays their calculated properties.

## 2. Technologies Used

- Python 3
- `abc` module – used to define abstract base classes and abstract methods.
- `math` module – used for mathematical calculations and π.
- `random` module – used to randomly generate shape objects and dimensions.

## 3. Project Structure

```text
3D-shapes-calculator/
│
├── main.py
├── README.md
│
└── screenshots/
    ├── results_table.png
    └── test_output.png
```

## 4. Classes and Methods Documentation

### Shape3D – Abstract Base Class

The `Shape3D` class inherits from Python's `ABC` class and serves as the abstract base class for all 3D shapes.

It defines two abstract methods:

- `surface_area()`: Defines the requirement for calculating the surface area of a shape.
- `volume()`: Defines the requirement for calculating the volume of a shape.

These methods are decorated with `@abstractmethod`, meaning that subclasses must implement both methods before their objects can be created.

The `Shape3D` class provides a common interface without specifying how each shape's calculations should be performed.

### Sphere

The `Sphere` class inherits from `Shape3D` and implements its abstract methods.

**Constructor:**

- `__init__(self, radius)`: Initializes a sphere with the given radius.

**Methods:**

- `surface_area()`: Calculates the surface area using the formula 4πr².
- `volume()`: Calculates the volume using the formula (4/3)πr³.

### Cylinder

The `Cylinder` class inherits from `Shape3D` and implements its abstract methods.

**Constructor:**

- `__init__(self, radius, height)`: Initializes a cylinder with the given radius and height.

**Methods:**

- `surface_area()`: Calculates the surface area using the formula 2πr(r + h).
- `volume()`: Calculates the volume using the formula πr²h.

### Cube

The `Cube` class inherits from `Shape3D` and implements its abstract methods.

**Constructor:**

- `__init__(self, side)`: Initializes a cube with the given side length.

**Methods:**

- `surface_area()`: Calculates the surface area using the formula 6a².
- `volume()`: Calculates the volume using the formula a³.

## 5. Random Shape Generation

The program uses Python's `random` module to generate a list containing 10 randomly selected shape objects.

The dimensions are generated within the following ranges:

| Dimension | Range |
|---|---|
| Sphere radius | 1–10 |
| Cylinder radius | 1–10 |
| Cylinder height | 5–20 |
| Cube side length | 1–10 |

Each generated object implements the same abstract interface defined by `Shape3D`.

## 6. How to Run the Program

**Requirements:** Python 3 must be installed.

1. Clone or download the GitHub repository.
2. Open a terminal in the project directory.
3. Run the program using:

```bash
python main.py
```

The program automatically generates 10 random 3D shape objects and displays their names, surface areas, and volumes.

No manual input is required.

## 7. Sample Input / Output

### Sample Input

No user input is required. The program automatically generates random shapes and their dimensions.

### Sample Output

```text
Shape: Sphere
Surface Area: 314.16
Volume: 523.60
--------------------
Shape: Cube
Surface Area: 96.00
Volume: 64.00
--------------------
```

*Note: The actual output varies each time the program runs because the shapes and dimensions are generated randomly.*

## 8. Screenshots

### Results Table

The following screenshot demonstrates the calculated surface areas and volumes of the generated shapes.

![Results Table](screenshots/results_table.png)

### Test Output

The following screenshot demonstrates the program executing successfully and displaying the properties of the generated shape objects.

![Test Output](screenshots/test_output.png)

## 9. Conclusion

This project demonstrates how abstraction can be implemented in Python using abstract base classes.

The `Shape3D` class defines a common interface through its abstract methods, while Sphere, Cylinder, and Cube provide their own implementations of the required calculations.

This approach ensures that every subclass follows the same structure while keeping the specific calculation details within each shape class.