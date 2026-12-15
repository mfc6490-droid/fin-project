"""
FinTrack — Personal Budget & Expense Tracker
CMPSC 131 Final Project

This program uses string methods to read transaction files.
It does not use the csv module.
"""

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


class Transaction:
    """This class stores the information for one transaction."""

    def __init__(self, date: str, description: str, category: str, amount: float):
        self.date = date
        self.description = description
        self.category = category
        self.amount = amount

    def to_line(self) -> str:
        """Put the information back into one line so it can be saved."""
        return self.date + "," + self.description + "," + self.category + "," + str(self.amount)

    def __str__(self) -> str:
        """Make the transaction easier to read when it gets printed."""
        return f"{self.date:<12} {self.description:<24} {self.category:<16} ${self.amount:>10.2f}"


class BudgetTracker:
    """This class keeps track of the transactions and budgets."""

    def __init__(self):
        self.transactions = []
        self.budget_limits = {}

    # This part reads the starting transactions and adds new ones.

    def load_from_file(self, filename: str) -> None:
        """Open the text file and turn each line into a transaction."""
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue

                # Each part of the transaction is separated by a comma.
                parts = line.split(",")
                if len(parts) != 4:
                    print("Skipping invalid line:", line)
                    continue

                date = parts[0].strip()
                description = parts[1].strip()
                category = parts[2].strip()

                try:
                    amount = float(parts[3].strip())
                except ValueError:
                    print("Skipping line with an invalid amount:", line)
                    continue

                self.add_transaction(date, description, category, amount)

    def add_transaction(self, date: str, description: str, category: str, amount: float) -> None:
        """Make a transaction and add it to our list."""
        transaction = Transaction(date, description, category, amount)
        self.transactions.append(transaction)

    # This part adds up the money for each category.

    def category_totals(self) -> dict:
        """Add up the amounts for each category and return the totals."""
        totals = {}

        # Go through the transactions and add each amount to its category.
        for transaction in self.transactions:
            category = transaction.category
            if category not in totals:
                totals[category] = 0.0
            totals[category] += transaction.amount

        return totals

    def set_budget_limit(self, category: str, limit: float) -> None:
        """Save the budget amount for this category."""
        self.budget_limits[category] = limit

    def print_category_summary(self) -> None:
        """Show how much is in each category and warn about budgets."""
        totals = self.category_totals()

        if len(totals) == 0:
            print("There are no transactions to summarize.")
            return

        print("\nCATEGORY SUMMARY")
        print("-" * 65)
        print(f"{'Category':<20}{'Net total':>16}{'Budget limit':>16}  Status")
        print("-" * 65)

        for category in sorted(totals):
            total = totals[category]
            limit_text = "Not set"
            status = ""

            if category in self.budget_limits:
                limit = self.budget_limits[category]
                limit_text = f"${limit:.2f}"
                # Expenses are negative, so a bigger expense has a smaller number.
                if total < -limit:
                    status = "*** OVER BUDGET ***"

            print(f"{category:<20}${total:>15.2f}{limit_text:>16}  {status}")

    # This part makes a table with one column for each month.

    def build_monthly_matrix(self) -> tuple:
        """
        Build a 2D list: rows are sorted categories and columns are months.
        Returns (categories_list, matrix).
        """
        categories = []

        # First, make a list of the categories that show up in the data.
        for transaction in self.transactions:
            if transaction.category not in categories:
                categories.append(transaction.category)

        categories.sort()
        matrix = []

        for category in categories:
            row = []
            for month_number in range(1, 13):
                row.append(0.0)
            matrix.append(row)

        for transaction in self.transactions:
            month_number = int(transaction.date.split("/")[0])
            category_index = categories.index(transaction.category)
            matrix[category_index][month_number - 1] += transaction.amount

        return categories, matrix

    def print_monthly_matrix(self) -> None:
        """Print the monthly totals in a table so they are easier to compare."""
        categories, matrix = self.build_monthly_matrix()

        if len(categories) == 0:
            print("There are no transactions to display.")
            return

        print("\nMONTHLY TRANSACTION MATRIX (expenses are negative)")
        print("-" * 145)
        print(f"{'Category':<18}", end="")
        for month in MONTHS:
            print(f"{month:>10}", end="")
        print()
        print("-" * 145)

        for i in range(len(categories)):
            print(f"{categories[i]:<18}", end="")
            for j in range(12):
                print(f"{matrix[i][j]:>10.2f}", end="")
            print()

    # This part looks for a purchase and refund with opposite amounts.

    def find_refund_matches(self) -> list:
        """
        Sort a copy by amount and use two pointers to find amounts
        that cancel each other out. Each transaction is used at most once.
        """
        # Sort a copy so the original list does not get rearranged.
        sorted_transactions = sorted(self.transactions, key=lambda item: item.amount)
        matches = []
        left = 0
        right = len(sorted_transactions) - 1

        while left < right:
            total = sorted_transactions[left].amount + sorted_transactions[right].amount

            if abs(total) <= 0.01:
                matches.append((sorted_transactions[left], sorted_transactions[right]))
                left += 1
                right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1

        return matches

    # This part searches for a date using recursion.

    def find_transactions_by_date(self, target_date: str) -> list:
        """
        Sort a copy by real calendar date, then use recursive binary search.
        The recursive helper searches both sides after a match so duplicate
        transactions on the same date are returned too.
        """
        # Sort a copy by year, month, and day before searching.
        sorted_transactions = sorted(self.transactions, key=lambda item: self.date_key(item.date))
        target_key = self.date_key(target_date)

        def recursive_search(low: int, high: int) -> list:
            if low > high:
                return []

            middle = (low + high) // 2
            middle_key = self.date_key(sorted_transactions[middle].date)

            if middle_key == target_key:
                found = [sorted_transactions[middle]]
                found += recursive_search(low, middle - 1)
                found += recursive_search(middle + 1, high)
                return found
            elif target_key < middle_key:
                return recursive_search(low, middle - 1)
            else:
                return recursive_search(middle + 1, high)

        return recursive_search(0, len(sorted_transactions) - 1)

    def date_key(self, date: str) -> tuple:
        """Convert MM/DD/YYYY into (year, month, day) for correct sorting."""
        parts = date.split("/")
        return int(parts[2]), int(parts[0]), int(parts[1])

    # This part saves information to files and reads it back.

    def export_report(self, filename: str) -> None:
        """Write the category summary and monthly matrix to a text file."""
        with open(filename, "w") as file:
            file.write("FINTRACK REPORT\n")
            file.write("==============================\n\n")
            file.write("CATEGORY SUMMARY\n")
            totals = self.category_totals()

            if len(totals) == 0:
                file.write("No transactions available.\n")
            else:
                for category in sorted(totals):
                    total = totals[category]
                    line = f"{category}: ${total:.2f}"
                    if category in self.budget_limits and total < -self.budget_limits[category]:
                        line += " *** OVER BUDGET ***"
                    file.write(line + "\n")

            categories, matrix = self.build_monthly_matrix()
            file.write("\nMONTHLY MATRIX (expenses are negative)\n")
            file.write(f"{'Category':<18}")
            for month in MONTHS:
                file.write(f"{month:>10}")
            file.write("\n")

            for i in range(len(categories)):
                file.write(f"{categories[i]:<18}")
                for j in range(12):
                    file.write(f"{matrix[i][j]:>10.2f}")
                file.write("\n")

        print("Report exported to", filename)

    def save_session(self, filename: str) -> None:
        """Save transactions followed by budget limits."""
        with open(filename, "w") as file:
            file.write("TRANSACTIONS\n")
            for transaction in self.transactions:
                file.write(transaction.to_line() + "\n")

            file.write("BUDGETS\n")
            for category in self.budget_limits:
                file.write(category + "," + str(self.budget_limits[category]) + "\n")

        print("Session saved to", filename)

    def load_session(self, filename: str) -> None:
        """Read a saved session and put the information back into the tracker."""
        self.transactions = []
        self.budget_limits = {}
        section = ""

        with open(filename, "r") as file:
            for line in file:
                line = line.strip()

                if line == "" or line == "TRANSACTIONS":
                    continue
                elif line == "BUDGETS":
                    section = "budgets"
                    continue

                parts = line.split(",")

                if section == "budgets":
                    if len(parts) == 2:
                        self.budget_limits[parts[0].strip()] = float(parts[1].strip())
                else:
                    if len(parts) == 4:
                        amount = float(parts[3].strip())
                        self.add_transaction(parts[0].strip(), parts[1].strip(),
                                             parts[2].strip(), amount)

        print("Session loaded from", filename)


def get_valid_amount(prompt: str) -> float:
    """Keep asking until the amount is actually a number."""
    while True:
        value = input(prompt).strip()
        try:
            return float(value)
        except ValueError:
            print("Please enter a valid number, such as 12.50.")


def main() -> None:
    tracker = BudgetTracker()

    # Keep showing the menu until the user picks option 12.
    while True:
        print("\n===== FinTrack Menu =====")
        print("1. Load transactions from file")
        print("2. View all transactions")
        print("3. Add a new transaction")
        print("4. Category summary")
        print("5. Monthly spending matrix")
        print("6. Set a budget limit")
        print("7. Find refund/purchase matches")
        print("8. Search for a transaction by date")
        print("9. Export report to file")
        print("10. Save session")
        print("11. Load session")
        print("12. Quit")

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                filename = input("Enter data filename [transactions.txt]: ").strip()
                if filename == "":
                    filename = "transactions.txt"
                before = len(tracker.transactions)
                tracker.load_from_file(filename)
                print(len(tracker.transactions) - before, "transaction(s) loaded.")

            elif choice == "2":
                if len(tracker.transactions) == 0:
                    print("No transactions loaded.")
                else:
                    print(f"\n{'Date':<12} {'Description':<24} {'Category':<16} {'Amount':>12}")
                    print("-" * 68)
                    for transaction in tracker.transactions:
                        print(transaction)

            elif choice == "3":
                date = input("Date (MM/DD/YYYY): ").strip()
                description = input("Description: ").strip()
                category = input("Category: ").strip()
                amount = get_valid_amount("Amount (negative for expense, positive for income/refund): ")
                tracker.add_transaction(date, description, category, amount)
                print("Transaction added.")

            elif choice == "4":
                tracker.print_category_summary()

            elif choice == "5":
                tracker.print_monthly_matrix()

            elif choice == "6":
                category = input("Category: ").strip()
                limit = get_valid_amount("Monthly budget limit: ")
                while limit < 0:
                    print("The budget limit cannot be negative.")
                    limit = get_valid_amount("Enter a non-negative budget limit: ")
                tracker.set_budget_limit(category, limit)
                print("Budget limit saved.")

            elif choice == "7":
                matches = tracker.find_refund_matches()
                if len(matches) == 0:
                    print("No matching purchase/refund pairs found.")
                else:
                    print("\nLIKELY PURCHASE/REFUND MATCHES")
                    for first, second in matches:
                        print(first)
                        print(second)
                        print("-" * 68)

            elif choice == "8":
                target_date = input("Enter date to search for (MM/DD/YYYY): ").strip()
                # Make sure the date looks like MM/DD/YYYY before searching.
                parts = target_date.split("/")
                if len(parts) != 3:
                    print("Please use MM/DD/YYYY.")
                else:
                    try:
                        month, day, year = int(parts[0]), int(parts[1]), int(parts[2])
                        if month < 1 or month > 12 or day < 1 or day > 31:
                            print("That date is not valid.")
                        else:
                            results = tracker.find_transactions_by_date(target_date)
                            if len(results) == 0:
                                print("No transactions found for that date.")
                            else:
                                for transaction in results:
                                    print(transaction)
                    except ValueError:
                        print("Please use a date with numeric month, day, and year.")

            elif choice == "9":
                filename = input("Report filename [fintrack_report.txt]: ").strip()
                if filename == "":
                    filename = "fintrack_report.txt"
                tracker.export_report(filename)

            elif choice == "10":
                filename = input("Save filename [fintrack_save.txt]: ").strip()
                if filename == "":
                    filename = "fintrack_save.txt"
                tracker.save_session(filename)

            elif choice == "11":
                filename = input("Save filename [fintrack_save.txt]: ").strip()
                if filename == "":
                    filename = "fintrack_save.txt"
                tracker.load_session(filename)

            elif choice == "12":
                print("Goodbye!")
                break

            else:
                print("Please choose a number from 1 to 12.")

        except FileNotFoundError:
            print("File not found. Check the filename and try again.")
        except ValueError:
            print("The file contains data that could not be read. Check its format.")


if __name__ == "__main__":
    main()
