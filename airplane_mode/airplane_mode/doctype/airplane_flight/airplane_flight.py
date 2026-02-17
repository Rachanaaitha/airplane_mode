import frappe
from frappe.website.website_generator import WebsiteGenerator

class AirplaneFlight(WebsiteGenerator):
    template = "templates/generators/airplane_flight.html"

    def validate(self):
        if not self.route:
            self.route = f"flight/{self.name}"



    def on_submit(self):
        self.status = "Completed"



