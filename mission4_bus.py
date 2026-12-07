
total_seats = 40
fare = 800
sold_tickets = 0
total_income = 0

while True:

    print("\n===== BUS TICKET COUNTER =====")
    print("1. ticket")
    print("2. sit")
    print("3. todays bill")
    print("4. close the counter")

    choice = input("choose the option: ")

    if choice == "1":

        if total_seats == 0:
            print("housefull!")
            continue

        tickets = input("how many ticket do you need: ")

        if not tickets.isdigit() or int(tickets) <= 0:
            print("give me right number of ticket")
            continue

        tickets = int(tickets)

        if tickets > total_seats:
            print(f"sorry, just {total_seats} left")
            continue

        passenger = input("type of passenger: ")

        if passenger == "normal":
            price = fare

        elif passenger == "student":
            price = fare * 0.80

        elif passenger == "child":
            price = fare * 0.50

        else:
            print("give me real type of passenger")
            continue

        amount = tickets * price

        if tickets >= 5:
            amount -= 100

        total_seats -= tickets
        sold_tickets += tickets
        total_income += amount

        print("\n======= TICKET RECEIPT =======")
        print(f"rute: dhaka → chitagong")
        print(f"type of passenger: {passenger}")
        print(f"tickets number: {tickets}")
        print(f"final fee: {tickets * price:.2f}")

        if tickets >= 5:
            print("group discount: ৳100")

        print(f"proper: {amount:.2f}")
        print("==============================")

        if total_seats == 0:
            print("houseful! ")

    elif choice == "2":

        print(f"sit: {total_seats}")

    elif choice == "3":

        print("\n======= TODAY'S REPORT =======")
        print(f"sold ticket: {sold_tickets}")
        print(f"total income: {total_income:.2f}")
        print(f"total seat: {total_seats}")
        print("==============================")

    elif choice == "4":

        print("\n======= FINAL REPORT =======")
        print(f"sold: {sold_tickets}")
        print(f"total: {total_income:.2f}")
        print(f"seat: {total_seats}")
        print("now close")
        break

    else:

        print("give me right option")
