class Property:
    def __init__(self, property_id, title, location, price, property_type, area):
        self.property_id = property_id
        self.title = title
        self.location = location
        self.price = price
        self.property_type = property_type
        self.area = area

    def display_property(self):
        print("\nProperty Details")
        print("ID:", self.property_id)
        print("Title:", self.title)
        print("Location:", self.location)
        print("Price:", self.price)
        print("Type:", self.property_type)
        print("Area:", self.area)


class PropertyManagement:
    def __init__(self):
        self.properties = []

    def add_property(self):
        property_id = input("Enter Property ID: ")
        title = input("Enter Property Title: ")
        location = input("Enter Location: ")
        price = input("Enter Price: ")
        property_type = input("Enter Property Type: ")
        area = input("Enter Area: ")

        new_property = Property(
            property_id, title, location, price, property_type, area
        )

        self.properties.append(new_property)
        print("\nProperty Added Successfully!")

    def show_properties(self):
        if not self.properties:
            print("No Properties Available.")
        else:
            for property in self.properties:
                property.display_property()


system = PropertyManagement()

while True:
    print("\n1. Add New Property")
    print("2. View All Properties")
    print("3. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        system.add_property()
    elif choice == "2":
        system.show_properties()
    elif choice == "3":
        print("Program Closed.")
        break
    else:
        print("Invalid Choice!")
