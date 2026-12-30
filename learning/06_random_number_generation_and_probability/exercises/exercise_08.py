"""Exercise 08: Retail Inventory Demand Simulation."""

import numpy as np


def simulate_inventory(
    rng: np.random.Generator,
    products: np.ndarray,
    average_demand: np.ndarray,
    inventory: np.ndarray,
    number_of_days: int,
) -> None:
    """Simulate daily Poisson demand and inventory fulfillment."""
    demand = rng.poisson(
        lam=average_demand[:, np.newaxis],
        size=(len(products), number_of_days),
    )

    stock = inventory[:, np.newaxis]

    fulfilled = np.minimum(demand, stock)
    lost_sales = np.maximum(demand - stock, 0)
    stockout_days = np.sum(demand > stock, axis=1)

    total_demand = np.sum(demand, axis=1)
    total_fulfilled = np.sum(fulfilled, axis=1)
    total_lost = np.sum(lost_sales, axis=1)

    availability = 1 - (stockout_days / number_of_days)
    fill_rate = total_fulfilled / total_demand

    print("\nINVENTORY SIMULATION RESULTS")

    for index, product in enumerate(products):
        print(f"\n{product}")
        print(f"Expected daily demand: {average_demand[index]}")
        print(f"Simulated daily demand: {np.mean(demand[index]):.2f}")
        print(f"Daily inventory: {inventory[index]}")
        print(f"Stockout days: {stockout_days[index]}")
        print(f"Availability: {availability[index]:.2%}")
        print(f"Fill rate: {fill_rate[index]:.2%}")
        print(f"Total demand: {total_demand[index]}")
        print(f"Units fulfilled: {total_fulfilled[index]}")
        print(f"Lost sales: {total_lost[index]}")

    print("\nOVERALL BUSINESS SUMMARY")
    print("Total demand:", np.sum(total_demand))
    print("Total fulfilled:", np.sum(total_fulfilled))
    print("Total lost sales:", np.sum(total_lost))
    print(f"Overall fill rate: {np.sum(total_fulfilled) / np.sum(total_demand):.2%}")


def main() -> None:
    rng = np.random.default_rng(seed=42)

    products = np.array(["Laptop", "Mouse", "Keyboard"])
    average_demand = np.array([12, 25, 8])
    inventory = np.array([15, 22, 10])

    number_of_days = 10_000

    print("=" * 60)
    print("          RETAIL INVENTORY INTELLIGENCE")
    print("=" * 60)

    print("\nSCENARIO")
    print("Each product has an assumed average daily demand.")
    print("Demand follows an independent Poisson model.")
    print("Inventory is fixed for each simulated day.")
    print("Unfulfilled demand is counted as lost sales.")

    simulate_inventory(
        rng,
        products,
        average_demand,
        inventory,
        number_of_days,
    )

    print("\n" + "=" * 60)
    print("SIMULATION COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()
