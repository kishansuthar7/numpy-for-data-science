"""Exercise 05: Element-wise and Matrix Operations."""

import numpy as np


def main() -> None:
    sales = np.array(
        [
            [120, 135, 150, 145, 160, 180],
            [200, 220, 210, 250, 260, 280],
            [150, 160, 170, 180, 190, 210],
            [80, 90, 85, 100, 110, 120],
        ]
    )

    monthly_weights = np.array([0.05, 0.10, 0.15, 0.20, 0.20, 0.30])

    print("EXERCISE 05: ELEMENT-WISE VS MATRIX OPERATIONS")
    print("-" * 55)

    elementwise_result = sales * sales
    print("Element-wise multiplication:\n", elementwise_result)

    weighted_sales_at = sales @ monthly_weights
    weighted_sales_dot = np.dot(sales, monthly_weights)
    weighted_sales_matmul = np.matmul(sales, monthly_weights)

    print("\nMatrix multiplication using @:", weighted_sales_at)
    print("Matrix multiplication using dot:", weighted_sales_dot)
    print("Matrix multiplication using matmul:", weighted_sales_matmul)

    print("\nInput sales shape:", sales.shape)
    print("Weight vector shape:", monthly_weights.shape)
    print("Output shape:", weighted_sales_at.shape)

    product_similarity = sales @ sales.T
    print("\nSales matrix multiplied by its transpose:")
    print(product_similarity)
    print("Result shape:", product_similarity.shape)

    print(
        "\nElement-wise multiplication combines corresponding elements. "
        "Matrix multiplication follows linear algebra rules."
    )


if __name__ == "__main__":
    main()
