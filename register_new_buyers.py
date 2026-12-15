
from storage import load_data, save_data


class Buyer:
    def __init__(self, buyer_id, name, phone, email, location, property_type, budget):
        self.buyer_id = buyer_id
        self.name = name
        self.phone = phone
        self.email = email
        self.location = location
        self.property_type = property_type
        self.budget = budget

    def to_dict(self):
        return {
            "buyer_id": self.buyer_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "location": self.location,
            "property_type": self.property_type,
            "budget": self.budget
        }


class BuyerManagement:

    def register_buyer(self):
        data = load_data()

        buyer_id = input("Enter Buyer ID: ")

        for buyer in data["buyers"]:
            if buyer["buyer_id"] == buyer_id:
                print("Buyer ID already exists!")
                return

        name = input("Enter Buyer Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")
        location = input("Enter Preferred Location: ")
        property_type = input("Enter Property Type: ")

        try:
            budget = float(input("Enter Maximum Budget: "))
        except ValueError:
            print("Invalid Budget!")
            return

        if not buyer_id or not name or not phone or not email or not location or not property_type:
            print("Please fill all fields!")
            return

        if "@" not in email or budget <= 0:
            print("Invalid information!")
            return

        buyer = Buyer(
            buyer_id,
            name,
            phone,
            email,
            location,
            property_type,
            budget
        )

        data["buyers"].append(buyer.to_dict())
        save_data(data)

        print("Buyer Registered Successfully!")


if __name__ == "__main__":
    buyer_management = BuyerManagement()
    buyer_management.register_buyer()
