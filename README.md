# Custom Python Fraction Math Class

A robust, object-oriented Python implementation of a `fraction` data type. This project provides seamless arithmetic operations between fraction objects, featuring automatic fraction reduction using GCD/LCM, handling of edge cases, and intuitive formatting.

---

## 🚀 Features

* **Automatic Simplification:** All fractions are reduced to their lowest terms upon instantiation using the Greatest Common Divisor (GCD).
* **Operator Overloading:** Native support for standard mathematical operators (`+`, `-`, `*`, `/`) via Python's magic methods (`__add__`, `__sub__`, `__mul__`, `__truediv__`).
* **Object Chaining:** Arithmetic operations return a fresh `fraction` object rather than a string or integer, allowing for chained calculations (e.g., `f1 + f2 * f3`).
* **Smart Formatting:** The `__str__` magic method automatically handles clean layouts, formatting whole numbers beautifully by dropping the denominator when `den == 1` (e.g., `4/1` displays as `4`).
* **Sign Standardization:** Automatically normalizes negative signs so that a negative denominator is flipped to the numerator (e.g., `1/-2` becomes `-1/2`).
* **Robust Error Handling:** Built-in defenses against math errors, including explicit `ValueError` blocks for zero denominators and `ZeroDivisionError` blocks for fraction division by zero.

---

## 🛠️ How It Works

The class encapsulates both the mathematical logic and the data structure of a rational number:

1. **`__init__(self, n, d)`**: Validates the denominator, standardizes the signs, calculates the GCD, and stores the simplified numerator (`self.num`) and denominator (`self.den`).
2. **`gcd(self, x, y)`**: An efficient implementation of Euclid's algorithm to find the greatest common divisor.
3. **`lcm(self, x, y)`**: Utilizes the GCD to safely compute the least common multiple for fraction addition and subtraction.

---

## 💻 Usage Example

### Interactive Menu
The repository includes an interactive console-based menu script to perform quick calculations:

```text
1. addition
2. subtraction
3. multiplication
4. division
5. exit
enter your choice: 1
enter numerator of first fraction: 1
enter denominator of first fraction: 2
enter numerator of second fraction: 1
enter denominator of second fraction: 2
sum of fractions is: 1
