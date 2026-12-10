# Calculator
A Python 3 calculator used from the Terminal, built step by step in SCCM4910.

## What it will do
Add, subtract, multiply and divide two numbers; display the result.

## How to run it
Run: python3 calculator.py

Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer.

Requires python 3.


# Batch Calculator
A Python 3 calculator used for multiple equation inputs via CSV file.

Builds from existing calculator.py

## How to run it
Run: python3 batch_runner.py data/normal.csv evidence/results_normal.csv

normal.csv can be a different file changed with your input calculations.
results_normal.csv can be a different file for output of calculations.
Operation must be either: add, subtract, multiply or divide.
Values entered must be numbers.

Requires python 3.

## Docker
The application can also be built and run inside a Docker container.

Build Docker image: docker build -t calculator .

Run inside Docker: docker run --rm calculator

Run pytest inside Docker container: docker run --rm --entrypoint pytest calculator -v

The Docker image includes pytest and the test files, allowing tests to automatically run inside the container.

## Acceptance criteria of batch calculator
Operation must be either add, subtract, multiply or divide.
Values entered must be numbers.
Checks errors in the following order:
UNKNOWN_OPERATION
INVALID_NUMBER
DIVISION_BY_ZERO


## How to Test
Run the tests: ./check.sh

The test results should all be PASSED with an exit status of 0.

## Dependencies
Install dependencies: python -m pip install -r requirements-dev.txt