"""Module 07: Linear Algebra with NumPy.

Scenario:
Analyze retail sales and solve a simple sales prediction problem
using linear algebra.
"""

import numpy as np


def main() -> None:
    print("=" * 65)
    print("                  NUMPY LINEAR ALGEBRA")
    print("=" * 65)

    # 1. VECTORS AND MATRICES
    np.array(["Laptop", "Mouse", "Keyboard", "Monitor"])
    stores = np.array(["Jaipur", "Delhi", "Mumbai"])

    sales = np.array(
        [
            [120, 200, 150, 80],
            [140, 180, 170, 90],
            [110, 220, 160, 100],
        ],
        dtype=np.float64,
    )

    prices = np.array([65000, 800, 2500, 12000], dtype=np.float64)

    print("\n1. VECTORS AND MATRICES")
    print("Sales matrix:\n", sales)
    print("Sales shape:", sales.shape)
    print("Price vector:", prices)
    print("Price vector shape:", prices.shape)
    print("Number of dimensions:", sales.ndim)

    # 2. VECTOR OPERATIONS
    print("\n2. VECTOR OPERATIONS")
    vector_a = np.array([3, 4, 5], dtype=np.float64)
    vector_b = np.array([1, 2, 3], dtype=np.float64)

    print("Vector addition:", vector_a + vector_b)
    print("Vector subtraction:", vector_a - vector_b)
    print("Scalar multiplication:", vector_a * 2)
    print("L1 norm:", np.linalg.norm(vector_a, ord=1))
    print("L2 norm:", np.linalg.norm(vector_a))
    print("Unit vector:", vector_a / np.linalg.norm(vector_a))

    # 3. MATRIX OPERATIONS
    print("\n3. MATRIX OPERATIONS")
    matrix_a = np.array([[1, 2], [3, 4]])
    matrix_b = np.array([[5, 6], [7, 8]])

    print("Addition:\n", matrix_a + matrix_b)
    print("Subtraction:\n", matrix_a - matrix_b)
    print("Element-wise multiplication:\n", matrix_a * matrix_b)
    print("Scalar multiplication:\n", matrix_a * 3)

    # 4. DOT PRODUCT AND MATRIX MULTIPLICATION
    print("\n4. DOT PRODUCT AND MATRIX MULTIPLICATION")
    print("Vector dot product:", np.dot(vector_a, vector_b))
    print("Vector inner product:", np.inner(vector_a, vector_b))

    matrix_c = np.array([[1, 2, 3], [4, 5, 6]])
    matrix_d = np.array([[7, 8], [9, 10], [11, 12]])

    print("Matrix C shape:", matrix_c.shape)
    print("Matrix D shape:", matrix_d.shape)
    print("C @ D:\n", matrix_c @ matrix_d)

    # 5. TRANSPOSE
    print("\n5. TRANSPOSE")
    print("Original shape:", sales.shape)
    print("Transposed shape:", sales.T.shape)
    print("Transposed matrix:\n", sales.T)

    # 6. DETERMINANT, RANK AND INVERSE
    print("\n6. DETERMINANT, RANK AND INVERSE")
    square_matrix = np.array([[4, 2], [1, 3]], dtype=np.float64)

    determinant = np.linalg.det(square_matrix)
    matrix_rank = np.linalg.matrix_rank(square_matrix)
    inverse = np.linalg.inv(square_matrix)

    print("Matrix:\n", square_matrix)
    print("Determinant:", determinant)
    print("Rank:", matrix_rank)
    print("Inverse:\n", inverse)
    print("Matrix multiplied by inverse:\n", square_matrix @ inverse)

    # 7. SOLVING LINEAR EQUATIONS
    print("\n7. SOLVING LINEAR EQUATIONS")
    coefficients = np.array([[2, 1], [1, 3]], dtype=np.float64)
    constants = np.array([8, 13], dtype=np.float64)

    solution = np.linalg.solve(coefficients, constants)

    print("Coefficient matrix:\n", coefficients)
    print("Constants:", constants)
    print("Solution [x, y]:", solution)
    print("Verification:", coefficients @ solution)

    # 8. EIGENVALUES AND EIGENVECTORS
    print("\n8. EIGENVALUES AND EIGENVECTORS")
    eigen_matrix = np.array([[4, 1], [2, 3]], dtype=np.float64)

    eigenvalues, eigenvectors = np.linalg.eig(eigen_matrix)

    print("Matrix:\n", eigen_matrix)
    print("Eigenvalues:", eigenvalues)
    print("Eigenvectors:\n", eigenvectors)

    print("\nEigenvector verification:")
    for index, eigenvalue in enumerate(eigenvalues):
        vector = eigenvectors[:, index]
        left_side = eigen_matrix @ vector
        right_side = eigenvalue * vector
        print("Verified:", np.allclose(left_side, right_side))

    # 9. RETAIL REVENUE ANALYSIS USING MATRIX MULTIPLICATION
    print("\n9. RETAIL REVENUE ANALYSIS")
    revenue_by_store = sales @ prices

    print("Revenue by store:")
    for store, revenue in zip(stores, revenue_by_store, strict=True):
        print(f"{store}: Rs. {revenue:,.2f}")

    print(f"Total revenue: Rs. {np.sum(revenue_by_store):,.2f}")

    # 10. LEAST-SQUARES SALES PREDICTION
    print("\n10. LEAST-SQUARES SALES PREDICTION")

    advertising_spend = np.array([1, 2, 3, 4, 5, 6], dtype=np.float64)
    observed_sales = np.array([5.2, 6.8, 9.1, 10.7, 13.2, 14.9])

    design_matrix = np.column_stack(
        (np.ones(advertising_spend.size), advertising_spend)
    )

    coefficients, residuals, rank, singular_values = np.linalg.lstsq(
        design_matrix,
        observed_sales,
        rcond=None,
    )

    predictions = design_matrix @ coefficients
    prediction_for_seven = np.array([1.0, 7.0]) @ coefficients

    errors = observed_sales - predictions
    rmse = np.sqrt(np.mean(errors**2))

    print("Design matrix shape:", design_matrix.shape)
    print("Intercept:", coefficients[0])
    print("Slope:", coefficients[1])
    print("Predictions:", predictions)
    print("Residuals:", errors)
    print("RMSE:", rmse)
    print(f"Predicted sales for advertising spend 7: {prediction_for_seven:.3f}")

    print("\n" + "=" * 65)
    print("LINEAR ALGEBRA ANALYSIS COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
