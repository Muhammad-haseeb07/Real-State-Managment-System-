
from storage import load_data, save_data

class Transaction:
    def __init__(self, transaction_id, buyer_id, seller_id, property_id, transaction_type, amount):
        self.transaction_id = transaction_id
        self.buyer_id = buyer_id
        self.seller_id = seller_id
        self.property_id = property_id
        self.transaction_type = transaction_type
        self.amount = amount

    def to_dict(self):
        return {
            "transaction_id": self.transaction_id,
            "buyer_id": self.buyer_id,
            "seller_id": self.seller_id,
            "property_id": self.property_id,
            "transaction_type": self.transaction_type,
            "amount": self.amount
        }

class TransactionManagement:
    def link_records(self):
        data = load_data()
        transaction_id = input("Enter Transaction ID: ")

        for t in data["transactions"]:
            if t["transaction_id"] == transaction_id:
                print("Transaction ID already exists!")
                return

        buyer_id = input("Enter Buyer ID: ")
        seller_id = input("Enter Seller ID: ")
        property_id = input("Enter Property ID: ")

        buyer = None
        seller = None
        property_record = None

        for b in data["buyers"]:
            if b["buyer_id"] == buyer_id:
                buyer = b

        for s in data["sellers"]:
            if s["seller_id"] == seller_id:
                seller = s

        for p in data["properties"]:
            if p["property_id"] == property_id:
                property_record = p

        if buyer is None or seller is None or property_record is None:
            print("Record not found!")
            return

        if property_record["status"] != "Available":
            print("Property is not available!")
            return

        transaction_type = input("Enter Type (Sale/Rental): ").title()

        if transaction_type != "Sale" and transaction_type != "Rental":
            print("Invalid Transaction Type!")
            return

        try:
            amount = float(input("Enter Amount: "))
            if amount <= 0:
                print("Amount must be greater than zero!")
                return
        except ValueError:
            print("Invalid Amount!")
            return

        transaction = Transaction(transaction_id, buyer_id, seller_id, property_id, transaction_type, amount)
        data["transactions"].append(transaction.to_dict())

        if transaction_type == "Sale":
            property_record["status"] = "Sold"
        else:
            property_record["status"] = "Rented"

        save_data(data)
        print("Transaction Linked Successfully!")

    def view_transactions(self):
        data = load_data()

        if len(data["transactions"]) == 0:
            print("No Transactions Found!")
            return

        for t in data["transactions"]:
            print("\nTransaction ID:", t["transaction_id"])
            print("Buyer ID:", t["buyer_id"])
            print("Seller ID:", t["seller_id"])
            print("Property ID:", t["property_id"])
            print("Transaction Type:", t["transaction_type"])
            print("Amount:", t["amount"])

if __name__ == "__main__":
    system = TransactionManagement()
    print("\n1. Link Buyer, Seller and Property")
    print("2. View Transactions")
    choice = input("Enter Your Choice: ")

    if choice == "1":
        system.link_records()
    elif choice == "2":
        system.view_transactions()
    else:
        print("Invalid Choice!")
