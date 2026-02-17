import frappe
import random

def execute():
    tickets = frappe.get_all(
        "Airplane Ticket",
        filters={"seat": ["is", "not set"]},
        pluck="name"
    )

    for ticket_name in tickets:
        ticket = frappe.get_doc("Airplane Ticket", ticket_name)

        number = random.randint(1, 99)
        letter = random.choice(["A", "B", "C", "D", "E"])
        ticket.seat = f"{number}{letter}"

        ticket.db_set("seat", ticket.seat)
