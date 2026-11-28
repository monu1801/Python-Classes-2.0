import json
import os


class TravelAgency:

    def __init__(self):
        self.hotel_file = "hotel.json"
        self.transport_file = "transport.json"

        self.places = {
            "North India": [
                "Jammu and Kashmir", "Haryana",
                "Punjab", "Himachal Pradesh"
            ],
            "South India": [
                "Kerala", "Tamil Nadu",
                "Andhra Pradesh", "Maharashtra",
                "Andaman and Nicobar"
            ],
            "East India": [
                "Assam", "Arunachal Pradesh", "Bihar",
                "West Bengal", "Uttar Pradesh"
            ],
            "West India": [
                "Gujarat", "Rajasthan"
            ],
            "Central India": [
                "Orissa", "Madhya Pradesh"
            ]
        }

        self.transport_rates = {
            "Air": (10000, 8000),
            "Train": (2000, 1000),
            "Bus": (800, 500)
        }

        self.hotel_rates = {
            "5 Star": (5000, 3000),
            "3 Star": (3000, 1500),
            "Normal": (1000, 500)
        }

    def load_data(self, filename):
        if os.path.exists(filename):
            with open(filename, "r") as file:
                return json.load(file)
        return []

    def save_data(self, filename, data):
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

    def view_places(self):
        print("\nTOURIST PLACES")

        regions = list(self.places.keys())

        for i in range(len(regions)):
            print(i + 1, regions[i])

        choice = int(input("Choose region: "))

        if choice < 1 or choice > len(regions):
            print("Invalid choice")
            return

        region = regions[choice - 1]

        print("\nPlaces in", region)

        for i in range(len(self.places[region])):
            print(i + 1, self.places[region][i])

    def reserve_transport(self):

        print("\nTRANSPORT RESERVATION")

        name = input("Enter name: ")
        address = input("Enter address: ")
        destination = input("Enter destination: ")

        print("\n1. Air")
        print("2. Train")
        print("3. Bus")

        choice = int(input("Choose transport: "))

        if choice == 1:
            transport = "Air"
        elif choice == 2:
            transport = "Train"
        elif choice == 3:
            transport = "Bus"
        else:
            print("Invalid choice")
            return

        executive = int(input("Executive tickets: "))
        economy = int(input("Economy tickets: "))

        rate1, rate2 = self.transport_rates[transport]

        amount = (executive * rate1) + (economy * rate2)

        record = {
            "name": name,
            "address": address,
            "destination": destination,
            "transport": transport,
            "executive": executive,
            "economy": economy,
            "amount": amount
        }

        data = self.load_data(self.transport_file)
        data.append(record)

        self.save_data(self.transport_file, data)

        print("\nTRANSPORT BOOKING SUCCESSFUL")
        print("Name:", name)
        print("Destination:", destination)
        print("Transport:", transport)
        print("Total Amount: Rs.", amount)

    def reserve_hotel(self):

        print("\nHOTEL RESERVATION")

        name = input("Enter name: ")
        address = input("Enter address: ")
        destination = input("Enter destination: ")
        hotel = input("Enter hotel name: ")

        print("\n1. 5 Star")
        print("2. 3 Star")
        print("3. Normal")

        choice = int(input("Choose hotel type: "))

        if choice == 1:
            hotel_type = "5 Star"
        elif choice == 2:
            hotel_type = "3 Star"
        elif choice == 3:
            hotel_type = "Normal"
        else:
            print("Invalid choice")
            return

        days = int(input("Number of days: "))
        deluxe = int(input("Deluxe rooms: "))
        non_deluxe = int(input("Non-deluxe rooms: "))

        rate1, rate2 = self.hotel_rates[hotel_type]

        amount = (deluxe * rate1 * days) + (non_deluxe * rate2 * days)

        record = {
            "name": name,
            "address": address,
            "destination": destination,
            "hotel": hotel,
            "hotel_type": hotel_type,
            "days": days,
            "deluxe": deluxe,
            "non_deluxe": non_deluxe,
            "amount": amount
        }

        data = self.load_data(self.hotel_file)
        data.append(record)

        self.save_data(self.hotel_file, data)

        print("\nHOTEL BOOKING SUCCESSFUL")
        print("Name:", name)
        print("Hotel:", hotel)
        print("Destination:", destination)
        print("Total Amount: Rs.", amount)

    def show_records(self, filename):

        data = self.load_data(filename)

        if len(data) == 0:
            print("No records found")
            return

        for record in data:
            print("\n------------------------")

            for key, value in record.items():
                print(key.capitalize(), ":", value)

    def search_record(self, filename):

        data = self.load_data(filename)

        name = input("Enter name to search: ").lower()

        found = False

        for record in data:
            if record["name"].lower() == name:
                print("\nRecord found:")

                for key, value in record.items():
                    print(key.capitalize(), ":", value)

                found = True

        if not found:
            print("Record not found")

    def delete_record(self, filename):

        data = self.load_data(filename)

        name = input("Enter name to delete: ").lower()

        new_data = []

        for record in data:
            if record["name"].lower() != name:
                new_data.append(record)

        if len(data) == len(new_data):
            print("Record not found")
        else:
            self.save_data(filename, new_data)
            print("Record deleted successfully")

    def edit_record(self, filename):

        data = self.load_data(filename)

        name = input("Enter name to edit: ").lower()

        found = False

        for record in data:
            if record["name"].lower() == name:

                print("Enter new details")

                record["name"] = input("New name: ")
                record["address"] = input("New address: ")
                record["destination"] = input("New destination: ")

                found = True
                break

        if found:
            self.save_data(filename, data)
            print("Record updated successfully")
        else:
            print("Record not found")

    def manage_records(self, filename):

        while True:

            print("\n1. View records")
            print("2. Delete record")
            print("3. Search record")
            print("4. Edit record")
            print("5. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.show_records(filename)

            elif choice == "2":
                self.delete_record(filename)

            elif choice == "3":
                self.search_record(filename)

            elif choice == "4":
                self.edit_record(filename)

            elif choice == "5":
                break

            else:
                print("Invalid choice")

    def main_menu(self):

        while True:

            print("\n========== TRAVEL AGENCY ==========")
            print("1. View Tourist Places")
            print("2. Reserve Transportation")
            print("3. Reserve Accommodation")
            print("4. View Existing Bookings")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.view_places()

            elif choice == "2":
                self.reserve_transport()

            elif choice == "3":
                self.reserve_hotel()

            elif choice == "4":

                print("\n1. Hotel Records")
                print("2. Transport Records")

                option = input("Choose record type: ")

                if option == "1":
                    self.manage_records(self.hotel_file)

                elif option == "2":
                    self.manage_records(self.transport_file)

                else:
                    print("Invalid choice")

            elif choice == "5":
                print("Thank you for using Travel Agency")
                break

            else:
                print("Invalid choice")


agency = TravelAgency()
agency.main_menu()