class Borrower:
    def __init__(self, name, contact, member_id):
        self.name = name
        self.contact = contact
        self.member_id = member_id

    def __str__(self):
        return f"Name: {self.name}, Contact: {self.contact}, ID: {self.member_id}"
