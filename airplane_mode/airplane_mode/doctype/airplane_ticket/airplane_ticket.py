# Copyright (c) 2026, Rachana and contributors
# For license information, please see license.txt

# import frappe
# from frappe.model.document import Document

# class AirplaneTicket(Document):
# 	pass


# import frappe
# from frappe.model.document import Document

# class AirplaneTicket(Document):

#     def validate(self):
#         total_add_ons = 0

#         for add_on in self.add_ons:
#             total_add_ons += add_on.amount or 0

#         self.total_amount = (self.flight_price or 0) + total_add_ons

import frappe
import random
from frappe.model.document import Document


class AirplaneTicket(Document):

    def validate(self):
        seen_items = set()
        total_add_ons = 0

        for add_on in self.add_ons:
            if add_on.item in seen_items:
                frappe.throw(f"Add-on '{add_on.item}' added more than once")

            seen_items.add(add_on.item)
            total_add_ons += add_on.amount or 0

        self.total_amount = (self.flight_price or 0) + total_add_ons

    def before_submit(self):
        if self.status != "Boarded":
            frappe.throw("Ticket can only be submitted when status is Boarded")

    def before_insert(self):
        number = random.randint(1, 99)
        letter = random.choice(["A", "B", "C", "D", "E"])
        self.seat = f"{number}{letter}"
