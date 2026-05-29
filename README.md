# My CS50P Final Project: A Simple CLI Calculator
#### Video Demonstration: https://youtube.com/shorts/ZZURBKMmCkI?si=NUb1XDLB02CZgJAu
## Project Description
For my final project in CS50P, I decided to build a 
command-line calculator written entirely in Python. I wanted to 
create a tool that runs directly in the terminal, which makes 
it fast, lightweight, and really easy to use. Instead of 
building a basic script that just does one single calculation 
and then closes out immediately, I designed this program around 
a continuous loop. This means the user can keep making 
calculations back-to-back, whether they want to add some 
numbers up, subtract, multiply, or divide, until they are 
completely finished and choose to type the exit option.
## Why I Chose a Calculator
I chose to build a terminal calculator because I wanted to 
focus on writing clean, modular code and handling bad user 
inputs. Even though a calculator sounds like a straightforward 
project, making sure that it does not crash when a user types 
in a letter instead of a number takes a bit of planning. This 
project gave me a great opportunity to practice defensive 
programming, keep my math logic completely separated from the 
user interface, and learn how to write robust unit tests using 
the pytest framework to check my work automatically.
## Main Features
- **Continuous Loop:** The application keeps running inside a 
menu loop so the user can perform multiple math operations in a 
single session without having to restart the script over and 
over again. - **Input Validation:** If someone accidentally 
inputs text, a letter, or a weird symbol when the program asks 
for numbers, the script intercepts that mistake using 
try-except blocks. It prints a quick warning message and sends 
the user right back to the main menu instead of crashing out 
with a ugly traceback error. - **Zero Division Protection:** 
Dividing by zero is a classic way to break a program. My 
division function explicitly looks out for a denominator of 
zero and returns a clear text warning instead of letting Python 
crash.
## Breakdown of the Code Structures
I split the project up into separate, independent functions 
inside `project.py`. Keeping the math logic outside of the main 
interface loop is a great practice because it means I can test 
the core math functions directly without needing to simulate 
typing inputs into the terminal window.
### The main() Function
This is the main hub of the entire application. When you launch 
the script, `main()` takes over and starts a `while True` loop. 
It prints out a clean menu showing the five options: Addition, 
Substraction, Multiplication, Division, and Exit. It captures 
what choice the user selects, strips out any extra spacing, and 
then asks for the two numbers. Once it has the numbers, it 
passes them down to the correct math function below and prints 
out the final calculated result on the screen.
### The ADD(p, q) Function
This is a simple helper function that takes two arguments, `p` 
and `q`. It calculates their sum and returns it straight back 
to the main loop. It does not have any print statements inside 
it, which makes it totally clean for automated testing.
### The SUB(p, q) Function
This function handles subtraction. It takes two numbers and 
subtracts the second one from the first one, returning the 
difference back to the user interface.
### The MULT(p, q) Function
This utility handles multiplication operations. It accepts two 
parameters and returns their direct product back to the main 
menu execution block.
### The DIV(p, q) Function
This handles the division logic. Before doing any math, it runs 
an internal `if` check to see if the second number is a zero. 
If it is zero, it alerts the user with a custom error message 
on the terminal and returns the error text so the program stays 
safe. Otherwise, it divides the two floats and sends the result 
back.
## Testing and Running the Code
To start the program and try out some calculations, run this 
command in your console: ```bash
python project.py
