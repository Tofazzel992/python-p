name = input("Customer Name: ")
unit = int(input("Electricity Unit: "))

if unit < 0:
    print("unit minus hote pare na")

else:
    if unit <= 75:
        bill = unit * 5

    elif unit <= 200:
        bill = (75 * 5) + (unit - 75) * 7

    elif unit <= 300:
        bill = (75 * 5) + (125 * 7) + (unit - 200) * 8

    else:
        bill = (75 * 5) + (125 * 7) + (100 * 8) + (unit - 300) * 10

    demand_charge = 50
    total = bill + demand_charge

    vat = total * 5 / 100
    final_bill = total + vat

    print("\n===== ELECTRICITY BILL =====")
    print(f"Customer Name: {name}")
    print(f"Electricity Unit: {unit}")
    print(f"Electricity Charge: {bill:.2f}")
    print(f"Demand Charge: {demand_charge:.2f}")
    print(f"VAT (5%): {vat:.2f}")
    print("---------------------------")
    print(f"Final Bill: {final_bill:.2f}")