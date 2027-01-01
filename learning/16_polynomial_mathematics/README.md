# Module 16 — Polynomial Mathematics

## Real-world scenario: Sensor Calibration

A temperature sensor may produce inaccurate readings.
We use polynomial fitting to learn the relationship between
sensor readings and reference measurements.

- x: sensor reading
- y: reference temperature
- prediction: estimated corrected temperature

## Learning objectives

1. Polynomial representation
2. Polynomial evaluation
3. Polynomial arithmetic
4. Differentiation
5. Integration
6. Root finding
7. Polynomial fitting
8. Model evaluation
9. Overfitting and extrapolation
10. Numerical stability

## 1. Polynomial representation

NumPy uses ascending coefficient order.

Polynomial([2, 3, 4]) represents:

2 + 3x + 4x^2

## 2. Evaluation

A Polynomial object can evaluate scalar and NumPy array inputs.

## 3. Arithmetic

Addition, subtraction and multiplication are supported.

## 4. Differentiation

The deriv() method calculates the derivative.

## 5. Integration

The integ() method calculates an antiderivative.
Definite integrals are evaluated using upper minus lower bounds.

## 6. Roots

The roots() method calculates the roots of a polynomial.
Roots can be real or complex.

## 7. Polynomial fitting

Polynomial.fit(x, y, deg=2) fits a polynomial of degree two.
It scales the fitting domain to improve numerical conditioning.

## 8. Model evaluation

RMSE = sqrt(mean((actual - predicted)^2))

Use held-out testing data to evaluate generalization.

## 9. Interpolation and extrapolation

Interpolation predicts inside the observed input range.
Extrapolation predicts outside that range.

High-degree polynomials can behave unpredictably outside the training range.

## Input contract

The reusable helpers accept non-empty, one-dimensional, finite, real numeric
arrays. Numeric strings, boolean arrays, complex values, NaN, and infinities
are rejected rather than silently converted into measurements.

## Exercises

1. Representation and evaluation
2. Polynomial arithmetic
3. Differentiation
4. Integration
5. Root finding
6. Polynomial fitting
7. Comparing polynomial degrees
8. End-to-end sensor calibration

## Project structure

learning/
    16_polynomial_mathematics/
        README.md
        examples/
        exercises/

tests/
    test_module_16.py

## Run main example

.\.venv\Scripts\python.exe learning\16_polynomial_mathematics\examples\01_polynomial_mathematics.py

## Run Module 16 tests

.\.venv\Scripts\python.exe -m pytest tests\test_module_16.py -v