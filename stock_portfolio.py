import csv


def make_table(portfolio, total_value):
    headers = ["Stock", "Price per Share", "Quantity", "Investment Value"]

    rows = []
    for stock in portfolio:
        rows.append([
            stock["name"],
            f"${stock['price']:.2f}",
            f"{stock['quantity']:g}",
            f"${stock['value']:.2f}",
        ])

    rows.append(["TOTAL", "", "", f"${total_value:.2f}"])

    # Set each column width based on its longest value
    widths = []
    for column_index, header in enumerate(headers):
        widest = max(
            len(header),
            *(len(row[column_index]) for row in rows)
        )
        widths.append(widest)

    def format_row(values):
        return "| " + " | ".join(
            str(value).ljust(widths[index])
            for index, value in enumerate(values)
        ) + " |"

    divider = "+-" + "-+-".join("-" * width for width in widths) + "-+"

    table_lines = [divider, format_row(headers), divider]
    table_lines.extend(format_row(row) for row in rows)
    table_lines.append(divider)

    return "\n".join(table_lines)


def main():
    portfolio = []

    while True:
        stock_name = input("Enter stock name (or 'done' to finish): ").strip()

        if stock_name.lower() == "done":
            break

        if not stock_name:
            print("Stock name cannot be empty.")
            continue

        try:
            price = float(input(f"Enter the price per share for {stock_name}: "))
            quantity = float(input(f"Enter the quantity of {stock_name}: "))

            if price <= 0 or quantity <= 0:
                print("Price and quantity must be greater than zero.")
                continue

        except ValueError:
            print("Please enter valid numbers.")
            continue

        portfolio.append({
            "name": stock_name,
            "price": price,
            "quantity": quantity,
            "value": price * quantity,
        })

    if not portfolio:
        print("No stocks were entered.")
        return

    total_value = sum(stock["value"] for stock in portfolio)
    table = make_table(portfolio, total_value)

    print("\nPortfolio Summary")
    print(table)

    file_type = input("\nSave results as txt or csv? ").strip().lower()

    if file_type == "txt":
        with open("portfolio.txt", "w", encoding="utf-8") as file:
            file.write("Portfolio Summary\n\n")
            file.write(table)
            file.write("\n")

        print("Saved table to portfolio.txt")

    elif file_type == "csv":
        with open("portfolio.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Stock",
                "Price per Share",
                "Quantity",
                "Investment Value",
            ])

            for stock in portfolio:
                writer.writerow([
                    stock["name"],
                    f"{stock['price']:.2f}",
                    f"{stock['quantity']:g}",
                    f"{stock['value']:.2f}",
                ])

            writer.writerow([])
            writer.writerow(["TOTAL", "", "", f"{total_value:.2f}"])

        print("Saved table data to portfolio.csv")

    else:
        print("Invalid choice. Enter txt or csv.")


if __name__ == "__main__":
    main()