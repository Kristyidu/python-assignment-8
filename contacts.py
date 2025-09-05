"""
TASK: Create a ContactBook class.

Requirements:
1. Store contacts in a dictionary (name → phone number).
2. Provide a method to add new contacts.
3. Provide a method to delete contacts.
4. Provide a method to search for a contact by name.
5. Provide a method to show all contacts.

Example Usage:
    book = ContactBook()
    book.add_contact("Alice", "08012345678")
    print(book.search_contact("Alice"))  # "08012345678"
"""

class ContactBook:
    def __init__(self):
        self.contacts = {} 

    def add_contact(self, name, phone_number):
        if name in self.contacts:
            print(f"Contact '{name}' already exists.")
        else:
            self.contacts[name] = phone_number
            print(f"Contact '{name}' added.")

    def delete_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
            print(f"Contact '{name}' deleted.")
        else:
            print(f"Contact '{name}' not found.")

    def search_contact(self, name):
        if name in self.contacts:
            return self.contacts[name]
        else:
            return "Contact not found."

    def show_all_contacts(self):
        return self.contacts.copy()  

book = ContactBook()
book.add_contact("Alice", "08012345678")
print(book.search_contact("Alice"))  
book.add_contact("Max", "07823456789")
print(book.show_all_contacts())     
book.delete_contact("Alice")
print(book.show_all_contacts())   