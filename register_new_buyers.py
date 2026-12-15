from storage import load_data, save_data


class Buyer:
    def __init__(self, buyer_id, name, phone, email, preferred_location, property_type, budget):
        self.buyer_id = buyer_id
        self.name = name
        self.phone = phone
        self.email = email
        self.preferred_location = preferred_location
        self.property_type = property_type
        self.budget = budget

    def to_dict(self):
        return {
            "buyer_id": self.buyer_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "preferred_location": self.preferred_location,
            "property_type": self.property_type,
            "budget": self.budget
        }


class BuyerManagement:
    def register_buyer(self):
        data = load_data()
        buyer_id = input("Enter Buyer ID: ").strip()
        if not buyer_id or any(b["buyer_id"] == buyer_id for b in data["buyers"]):
            print("Invalid or already used Buyer ID.")
            return

        name = input("Enter Buyer Name: ").strip()
        phone = input("Enter Phone Number: ").strip()
        email = input("Enter Email: ").strip()
        location = input("Enter Preferred Location: ").strip()
        property_type = input("Enter Property Type: ").strip()
        try:
            budget = float(input("Enter Maximum Budget: ").replace(",", ""))
        except ValueError:
            print("Please enter a valid budget.")
            return

        if not all([name, phone, email, location, property_type]) or budget <= 0 or "@" not in email:
            print("Please enter valid information in all fields.")
            return

        buyer = Buyer(buyer_id, name, phone, email, location, property_type, budget)
        data["buyers"].append(buyer.to_dict())
        save_data(data)
        print("Buyer Registered Successfully!")


if __name__ == "__main__":
    BuyerManagement().register_buyer()
