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
        transaction_id = input("Enter Transaction ID: ").strip()
        if not transaction_id or any(t["transaction_id"] == transaction_id for t in data["transactions"]):
            print("Invalid or already used Transaction ID.")
            return

        buyer_id = input("Enter Buyer ID: ").strip()
        seller_id = input("Enter Seller ID: ").strip()
        property_id = input("Enter Property ID: ").strip()

        buyer = next((b for b in data["buyers"] if b["buyer_id"] == buyer_id), None)
        seller = next((s for s in data["sellers"] if s["seller_id"] == seller_id), None)
        property_record = next((p for p in data["properties"] if p["property_id"] == property_id), None)

        if not buyer or not seller or not property_record:
            print("Buyer, Seller or Property record not found. Please check the IDs.")
            return
        if property_record["status"] != "Available":
            print("This property is not available.")
            return

        transaction_type = input("Enter Transaction Type (Sale/Rental): ").strip().title()
        if transaction_type not in ["Sale", "Rental"]:
            print("Transaction type must be Sale or Rental.")
            return
        try:
            amount = float(input("Enter Sale/Rental Amount: ").replace(",", ""))
            if amount <= 0:
                raise ValueError
        except ValueError:
            print("Please enter a valid amount.")
            return

        transaction = Transaction(transaction_id, buyer_id, seller_id, property_id, transaction_type, amount)
        data["transactions"].append(transaction.to_dict())
        property_record["status"] = "Sold" if transaction_type == "Sale" else "Rented"
        save_data(data)
        print("Buyer, Seller and Property Linked Successfully!")
        print("Transaction Type:", transaction_type)

    def view_transactions(self):
        data = load_data()
        if not data["transactions"]:
            print("No Transactions Found.")
            return
        for transaction in data["transactions"]:
            buyer = next((b for b in data["buyers"] if b["buyer_id"] == transaction["buyer_id"]), {})
            seller = next((s for s in data["sellers"] if s["seller_id"] == transaction["seller_id"]), {})
            property_record = next((p for p in data["properties"] if p["property_id"] == transaction["property_id"]), {})
            print("\nTransaction ID:", transaction["transaction_id"])
            print("Type:", transaction["transaction_type"])
            print("Buyer:", buyer.get("name", "Not Found"), "| ID:", transaction["buyer_id"])
            print("Seller:", seller.get("name", "Not Found"), "| ID:", transaction["seller_id"])
            print("Property:", property_record.get("title", "Not Found"), "| ID:", transaction["property_id"])
            print("Amount:", transaction["amount"])


if __name__ == "__main__":
    system = TransactionManagement()
    print("1. Link Buyer, Seller and Property")
    print("2. View Transactions")
    choice = input("Enter Your Choice: ").strip()
    if choice == "1":
        system.link_records()
    elif choice == "2":
        system.view_transactions()
    else:
        print("Invalid Choice!")
