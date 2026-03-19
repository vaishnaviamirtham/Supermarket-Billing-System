import pandas as pd

items = []

print("-----Supermarket Billing System-----")

while True:
    name = input("Enter item name (or type 'done' to finish): ")

    if name.lower() == 'done':
        break

    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price per unit: "))

    total_price = quantity * price

    items.append([name, quantity, price, total_price])
#Create Dataframe
df = pd.DataFrame(items, columns=['name', 'quantity', 'price', 'total_price'])

#Calculate Totals
subtotal = df["total_price"].sum()
gst = subtotal * 0.05
grand_total = subtotal + gst


summary_df = pd.DataFrame([["", "", "Subtotal", subtotal], ["", "", "GST (5%)", gst], ["", "", "Grand Total", grand_total]], columns=['name', 'quantity', 'price', 'total_price'])

final_df = pd.concat([df, summary_df], ignore_index=True)
final_df.to_csv("Supermarket_Bill.csv", index = False)

print("\n------ KOVAI_SUPERMARKET BILL SUMMARY -----")
print(df.to_string(index=False))
print("-" * 30)
print(f"Subtotal: {subtotal:>10.2f}")
print(f"GST (5%): {grand_total:>10.2f}")
print(f"Grand Total: {grand_total:>10.2f}")
print("-" * 30)

#final_df.to_csv("Supermarket_Bill.csv", index = False)

print("\nBill saved as Supermarket_Bill.csv")

"""
#Display Bill
print("\n-----BILL-----")
print(df)
print("\nSubtotal:", subtotal)
print("GST (5%):", gst)
print("Grand Total:", grand_total)


df.loc[""] = ["", "", "Subtotal", subtotal]
df.loc[" "] = ["", "", "GST(5%)", gst]
df.loc[" "] = ["", "", "Grand Total", grand_total]

df.to_csv("Supermarket_Bill.csv", index = False)

print("\nBill saved as supermarket_bill.csv")
"""