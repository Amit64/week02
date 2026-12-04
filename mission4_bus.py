
total_seats = 40
available_seats = 40
fare = 800

total_tickets_sold = 0
total_income = 0

while True:
    print("\n===== BUS TICKET COUNTER =====")
    print("Route: Dhaka -> Chattogram")
    print("1. Buy Ticket")
    print("2. Show Available Seats")
    print("3. Today's Summary")
    print("4. Close Counter")

    choice = input("Enter your choice: ")

    
    if choice == "1":

        if available_seats == 0:
            print("হাউসফুল! 🎉")
            continue

        
        while True:
            quantity_input = input("How many tickets do you need? ")

            if quantity_input.isdigit() and int(quantity_input) > 0:
                quantity = int(quantity_input)
                break
            else:
                print("Invalid quantity! Enter a positive number.")

        
        if quantity > available_seats:
            print(f"দুঃখিত, মাত্র {available_seats} টা সিট বাকি")

        else:
            passenger_type = input(
                "Passenger type (general/student/child): "
            ).lower()

            
            if passenger_type == "student":
                discount_rate = 0.20

            elif passenger_type == "child":
                discount_rate = 0.50

            elif passenger_type == "general":
                discount_rate = 0

            else:
                print("Invalid passenger type!")
                continue

            
            subtotal = quantity * fare

            passenger_discount = subtotal * discount_rate

            final_price = subtotal - passenger_discount

            
            group_discount = 0

            if quantity >= 5:
                group_discount = 100
                final_price -= group_discount

            
            available_seats -= quantity

            total_tickets_sold += quantity

            total_income += final_price

            
            print("\n====== TICKET RECEIPT ======")
            print("Route: Dhaka -> Chattogram")
            print(f"Passenger Type: {passenger_type}")
            print(f"Number of Tickets: {quantity}")
            print(f"Ticket Price: ৳{subtotal:.2f}")
            print(f"Passenger Discount: ৳{passenger_discount:.2f}")
            print(f"Group Discount: ৳{group_discount:.2f}")
            print(f"Total Amount: ৳{final_price:.2f}")
            print(f"Remaining Seats: {available_seats}")
            print("============================")

            if available_seats == 0:
                print("হাউসফুল!")

    
    elif choice == "2":
        print(f"Available Seats: {available_seats}")

    
    elif choice == "3":
        print("\n====== TODAY'S SUMMARY ======")
        print(f"Total Tickets Sold: {total_tickets_sold}")
        print(f"Total Income: ৳{total_income:.2f}")
        print(f"Remaining Seats: {available_seats}")

    
    elif choice == "4":
        print("\n====== FINAL SUMMARY ======")
        print(f"Total Tickets Sold: {total_tickets_sold}")
        print(f"Total Income: ৳{total_income:.2f}")
        print(f"Remaining Seats: {available_seats}")
        print("Counter Closed. Thank you!")
        break

   
    else:
        print("সঠিক অপশন দিন")