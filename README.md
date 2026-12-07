# Calculator
A Python 3 calculator used from the Terminal, built step by step in SCCM4910.

## What it will do
Add, subtract, multiply and divide two numbers; display the result.

Builds from existing calculator.py

## How to run it
Run: python3 calculator.py
Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer.

Requires python 3 for run.sh

## Test
Run: ./check.sh
The five test results should all be PASSED with an exit status of 0.

## Acceptance criteria of batch calculator
Operation must be either: add, subtract, multiply or divide.
Values must be numbers.
Checks errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.