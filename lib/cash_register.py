#!/usr/bin/env python3
# lib/cash_register.py
# CashRegister class for an e-commerce cash register

class CashRegister:
    """A cash register that tracks items, totals, and transactions."""

    def __init__(self, discount=0):
        # Optional discount percentage (0-100), defaults to 0
        self.discount = discount
        # Running total of all items added
        self.total = 0
        # Flat list of all item names added (repeated per quantity)
        self.items = []
        # List of transaction dicts: { "item": str, "price": float, "quantity": int }
        self.previous_transactions = []

    # ---------- PROPERTY: discount ----------

    @property
    def discount(self):
        """Returns the current discount percentage."""
        return self._discount

    @discount.setter
    def discount(self, value):
        """Validates discount is an integer between 0 and 100 inclusive."""
        if not isinstance(value, int) or value < 0 or value > 100:
            print("Not valid discount")
            self._discount = 0
        else:
            self._discount = value

    # ---------- METHOD: add_item ----------

    def add_item(self, title, price, quantity=1):
        """
        Adds an item to the register.
        title    (str)   - name of the item
        price    (float) - price per single unit
        quantity (int)   - number of units, defaults to 1
        """
        # Add the full cost of this line to the running total
        self.total += price * quantity

        # Append the item name once per unit into the items list
        for _ in range(quantity):
            self.items.append(title)

        # Record the full transaction for later reference/voiding
        self.previous_transactions.append({
            "item": title,
            "price": price,
            "quantity": quantity
        })

    # ---------- METHOD: apply_discount ----------

    def apply_discount(self):
        """
        Applies the stored discount percentage to the current total.
        Prints a success message with the new total.
        If discount is 0, prints an error message instead.
        """
        # Guard: no discount configured
        if self._discount == 0:
            print("There is no discount to apply.")
            return

        # Apply the percentage discount to the running total
        self.total = self.total * ((100 - self._discount) / 100)

        # Print the success message the test expects (formatted as integer if whole number)
        discounted = int(self.total) if self.total == int(self.total) else self.total
        print(f"After the discount, the total comes to ${discounted}.")

    # ---------- METHOD: void_last_transaction ----------

    def void_last_transaction(self):
        """
        Completely removes the last transaction,
        restoring total and items to their previous state.
        """
        # Guard: nothing to void
        if not self.previous_transactions:
            print("There are no transactions to void.")
            return

        # Pop the most recent transaction
        last = self.previous_transactions.pop()

        # Subtract its total cost from the running total
        self.total -= last["price"] * last["quantity"]

        # Remove its items from the flat items list (from the right)
        for _ in range(last["quantity"]):
            for i in range(len(self.items) - 1, -1, -1):
                if self.items[i] == last["item"]:
                    self.items.pop(i)
                    break
