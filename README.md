---

# circle.py

A Python program that reads the radius of a circle and calculates its diameter, circumference, and area.

### How It Works

The program reads the radius with `float(input(...))`. It calculates the diameter as `radius * 2`, the circumference as `2 * math.pi * radius`, and the area as `math.pi * radius ** 2`, printing each result with two decimal places using `%.2f`.

### Features

- User input converted with `float(input(...))`
- `math.pi` from the `math` module
- Exponent operator `**`
- Formatted output with `%.2f`

### How to Run

```bash
python circle.py
```

### Example

```
Please enter the radius of the circle
5
The diameter is 10.00

The circumference is 31.42

The area is 78.54

```
