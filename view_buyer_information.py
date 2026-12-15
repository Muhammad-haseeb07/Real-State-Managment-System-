from storage import load_data


class BuyerInformation:
    def view_buyers(self):
        data = load_data()
        if not data["buyers"]:
            print("No Buyer Records Found.")
            return

        for buyer in data["buyers"]:
            print("\nBuyer Information")
            print("Buyer ID:", buyer["buyer_id"])
            print("Name:", buyer["name"])
            print("Phone:", buyer["phone"])
            print("Email:", buyer["email"])
            print("Preferred Location:", buyer["preferred_location"])
            print("Property Type:", buyer["property_type"])
            print("Budget:", buyer["budget"])

    def search_buyer(self):
        data = load_data()
        buyer_id = input("Enter Buyer ID: ").strip()
        for buyer in data["buyers"]:
            if buyer["buyer_id"] == buyer_id:
                print("\nBuyer Information")
                for key, value in buyer.items():
                    print(key.replace("_", " ").title() + ":", value)
                return
        print("Buyer Not Found.")


if __name__ == "__main__":
    system = BuyerInformation()
    print("1. View All Buyers")
    print("2. Search Buyer by ID")
    choice = input("Enter Your Choice: ").strip()
    if choice == "1":
        system.view_buyers()
    elif choice == "2":
        system.search_buyer()
    else:
        print("Invalid Choice!")
