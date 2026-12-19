# College Python Project

A collection of beginner Python exercises covering arithmetic, conditions, loops,
lists, functions, and a simple guessing game.

## Practice Program

The complete code is in [`1/practice.py`](1/practice.py). It contains these 20
exercises:

1. Basic arithmetic operations
2. Tip calculator
3. Even or odd number checker
4. Name and age greeting
5. Celsius to Fahrenheit conversion
6. Three-item price calculator
7. Username and password check
8. Number range checker
9. Leap-year checker
10. Positive, negative, or zero checker and score grading
11. Ticket-price calculator
12. Multiplication table
13. Names with their positions
14. Sum of even numbers from 1 to 50
15. Countdown using a `while` loop
16. Password loop
17. Number guessing game
18. `is_even()` function
19. `calculate_area()` function
20. `create_receipt()` function

## Important Code Examples

```python
def is_even(number):
	return number % 2 == 0


def calculate_area(length, width):
	return length * width


def create_receipt(item, price, quantity):
	total = price * quantity
	return (
		f"Item: {item}\n"
		f"Price: ${price:.2f}\n"
		f"Quantity: {quantity}\n"
		f"Total: ${total:.2f}"
	)
```

## How to Run

From the project directory, run:

```bash
python 1/practice.py
```

The program asks for input for exercises 1 through 17. The guessing-game
number is generated randomly, so its final answer differs on each run.

## Sample Output

The following is one example run. Inputs are shown after each prompt.

```text
enter a first number: 10
enter a second number: 3
13
7
30
3.3333333333333335
1
3
1000

enter a bill amount 100
enter a tip percentage 15
The tip amount is: 15.0
The total amount is : 115.0

enter a number: 4
The number is even

enter your name: Aakash
enter your age: 21
Hello Aakash, you are 21 years old.

enter a temperature in celsius: 25
The temperature in fahrenheit is: 77.0

The sum of all even numbers from 1 to 50 is: 650
10
9
8
7
6
5
4
3
2
1
Liftoff!

True
False
True
50
21
24
```

For example, calling the receipt function with `create_receipt("Book", 12.5,
2)` returns:

```text
Item: Book
Price: $12.50
Quantity: 2
Total: $25.00
```

 
