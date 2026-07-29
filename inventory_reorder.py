import csv
restock_items = []
with open("inventory.csv", "r") as file:    
    reader = csv.DictReader(file)
    for row in reader:
        quantity = int(row["Current Quantity"])
        threshold = int(row["Reorder Threshold"])
        if quantity < threshold:
            if quantity < threshold * 0.25:
                priority = "CRITICAL"
            else:
                priority = "LOW"
            reorder_quantity = threshold - quantity
            restock_items.append({
                "Item": row["Item"],
                "Quantity": quantity,
                "Threshold": threshold,
                "Priority": priority,
                "Reorder": reorder_quantity
            })
print("=" * 45)
print("        RESTOCK REPORT")
print("=" * 45)

if len(restock_items) == 0:
    print("All items are sufficiently stocked.")
else:
    for item in restock_items:

        print(f"Item      : {item['Item']}")
        print(f"Quantity  : {item['Quantity']}")
        print(f"Threshold : {item['Threshold']}")
        print(f"Priority  : {item['Priority']}")
        print(f"Reorder   : {item['Reorder']} units")
        print("-" * 45)
with open("restock_report.csv", "w", newline="") as report:
    fieldnames = [
        "Item",
        "Quantity",
        "Threshold",
        "Priority",
        "Reorder"
    ]

    writer = csv.DictWriter(report, fieldnames=fieldnames)
    writer.writeheader()
    for item in restock_items:
        writer.writerow(item)

print("\nReport saved successfully as restock_report.csv")