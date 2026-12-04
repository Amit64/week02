
balance = 25000
correct_pin = "1234"
attempts = 0
auth = False


while attempts < 3:

    pin = input("Enter your PIN: ")

    if pin == correct_pin:
        auth = True
        print("\nPIN correct! Welcome to ATM.")
        break

    else:
        attempts += 1
        remaining = 3 - attempts

        if remaining > 0:
            print(f"Wrong PIN! {remaining} attempts remaining.")

        else:
            print("আপনার কার্ড আটকে গেছে 🔒")



if auth:

    while True:

        print(f"\nAvailable Balance: ৳{balance}")

        
        while True:

            amount = int(input("Enter withdrawal amount: "))

            if amount == 0:
                print("লেনদেন বাতিল")
                break

            elif amount < 0:
                print("সঠিক টাকার পরিমাণ দিন")

            elif amount % 500 != 0:
                print("৳500-এর গুণিতক দিন")

            elif amount > 20000:
                print("একবারে সর্বোচ্চ ৳20,000")

            elif amount > balance:
                print("পর্যাপ্ত ব্যালেন্স নেই")

            else:
                break

        
        if amount == 0:
            break

        
        notes_1000 = amount // 1000
        remaining = amount % 1000

        notes_500 = remaining // 500

        
        balance -= amount

        # Receipt
        print("\n========== ATM RECEIPT ==========")
        print(f"Withdrawn Amount : ৳{amount}")
        print("---------------------------------")
        print(f"৳1000 Notes      : {notes_1000}")
        print(f"৳500 Notes       : {notes_500}")
        print("---------------------------------")
        print(f"Remaining Balance: ৳{balance}")
        print("----------------------------------")

        # Ask Another Transaction?
        ask = input("\nআরেকটা লেনদেন করবেন? (y/n): ")

        if ask.lower() != "y":
            print("ধন্যবাদ! ATM ব্যবহার করার জন্য।")
            break
