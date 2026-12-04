
# Electricity Bill Calculator

customer_name = input("Enter customer name: ")
units = float(input("Enter total units: "))
slab1 = min(units, 75)

slab2 = min(max(units - 75, 0), 125)

slab3 = min(max(units - 200, 0), 100)

slab4 = max(units - 300, 0)
if units < 0:
    print("ইউনিট মাইনাস হতে পারে না")

else:
    
    if units <= 75:
        cost = units * 5
    elif units <= 200:
        cost = (75 * 5) + ((units - 75) * 7)
    elif units <= 300:
        cost = (75 * 5) + (125 * 7) + ((units - 200) * 8)
    else:
        cost = (75 * 5) + (125 * 7) + (100 * 8) + ((units - 300) * 10)
    
    demand_charge = 50
    subtotal = cost + demand_charge
    vat = subtotal * 0.05
    total_bill = subtotal + vat

    # Electricity Bill Receipt
    print("\n========== ELECTRICITY BILL ==========")
    if slab1 > 0:
        print("1–75 units:", slab1, "× 5 =", slab1 * 5)

    if slab2 > 0:
        print("76–200 units:", slab2, "× 7 =", slab2 * 7)

    if slab3 > 0:
        print("201–300 units:", slab3, "× 8 =", slab3 * 8)

    if slab4 > 0:
        print("301 and above:", slab4, "× 10 =", slab4 * 10)
    
    print(f"Customer Name : {customer_name}")
    print(f"Total Units   : {units:.2f}")
    print("--------------------------------------")
    print(f"Electricity Cost : ৳{cost:.2f}")
    print(f"Demand Charge    : ৳{demand_charge:.2f}")
    print(f"Subtotal         : ৳{subtotal:.2f}")
    print(f"VAT (5%)         : ৳{vat:.2f}")
    print("--------------------------------------")
    print(f"Total Bill       : ৳{total_bill:.2f}")
    print("======================================")
