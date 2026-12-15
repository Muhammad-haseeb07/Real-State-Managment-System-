
from storage import load_data


class BuyerInformation:

    def view_buyers(self):
        data = load_data()

        if len(data["buyers"]) == 0:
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

        buyer_id = input("Enter Buyer ID: ")

        for buyer in data["buyers"]:
            if buyer["buyer_id"] == buyer_id:
                print("\nBuyer Information")
                print("Buyer ID:", buyer["buyer_id"])
                print("Name:", buyer["name"])
                print("Phone:", buyer["phone"])
                print("Email:", buyer["email"])
                print("Preferred Location:", buyer["preferred_location"])
                print("Property Type:", buyer["property_type"])
                print("Budget:", buyer["budget"])
                return

        print("Buyer Not Found.")


if __name__ == "__main__":
    system = BuyerInformation()

    print("1. View All Buyers")
    print("2. Search Buyer by ID")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        system.view_buyers()

    elif choice == "2":
        system.search_buyer()

    else:
        print("Invalid Choice!")
