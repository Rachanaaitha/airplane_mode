import frappe

def get_context(context):
    name = frappe.form_dict.get("name")

    if not name:
        frappe.throw("Flight not specified")

    flight = frappe.get_doc("Airplane Flight", name)

    # Format duration
    total_seconds = float(flight.duration or 0)
    hours = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)

    context.flight = flight
    context.duration_formatted = f"{hours}h {minutes}m"
