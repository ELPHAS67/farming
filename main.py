# Simple Farming Helper
# Estimate the profit from selling a harvested crop.

def calculate_profit():
    print("\n=== Farm Profit Calculator ===")

    crop = input("Enter crop name: ").strip() or "Your crop"

    try:
        quantity = float(input("Harvest quantity (kg): "))
        price = float(input("Selling price per kg: "))
        expenses = float(input("Total farming expenses: "))

        if quantity < 0 or price < 0 or expenses < 0:
            print("Please enter values that are zero or greater.")
            return

        revenue = quantity * price
        profit = revenue - expenses

        print("\n--- Farm Report ---")
        print(f"Crop: {crop}")
        print(f"Harvest: {quantity:,.2f} kg")
        print(f"Sales revenue: KSh {revenue:,.2f}")
        print(f"Expenses: KSh {expenses:,.2f}")
        print(f"Estimated profit: KSh {profit:,.2f}")

        if profit > 0:
            print("Result: Your farm made a profit.")
        elif profit < 0:
            print("Result: Your farm made a loss.")
        else:
            print("Result: You broke even.")

    except ValueError:
        print("Invalid input. Please enter numbers for quantity, price, and expenses.")


if __name__ == "__main__":
    calculate_profit()
