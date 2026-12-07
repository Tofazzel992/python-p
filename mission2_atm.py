
attempt = 0
correct_pin = 1234
balance = 25000

 
while attempt < 3:
    pin = int(input("Enter PIN: "))

    if pin == correct_pin:
        print("correct PIN")
        break
    else:
        attempt += 1
        print(f"wrong pin! so {3 - attempt} chance")

if attempt == 3:
    print("card is blocked ")

else:
     
    while True:
        amount = int(input("how much? "))

        if amount == 0:
            print("dissmiss")
            break 

        elif amount % 500 != 0:
            print("500-এর গুণিতক দিন")
            continue

        elif amount > 20000:
            print("highest amount is 20,000")
            continue

        elif amount > balance:
            print("not enough")
            continue

        else:
             
            thousand = amount // 1000
            five_hundred = (amount % 1000) // 500

            balance -= amount

             
            print("\n===== ATM RECEIPT =====")
            print(f"you have: {amount}")
            print(f"1000 note: {thousand} ")
            print(f"500 note: {five_hundred} ")
            print(f"last balance: {balance}")
            print("=======================")

        again = input("do you want again? (y/n): ")

        if again.lower() != "y":
            print("thanks")
            break
