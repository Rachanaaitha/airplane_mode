// Copyright (c) 2026, Rachana and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airplane Ticket", {
    refresh(frm) {

        // Add button only if document is saved
        if (!frm.is_new()) {

            frm.add_custom_button("Assign Seat", function () {

                let dialog = new frappe.ui.Dialog({
                    title: "Assign Seat",
                    fields: [
                        {
                            label: "Seat Number",
                            fieldname: "seat_number",
                            fieldtype: "Data",
                            reqd: 1
                        }
                    ],
                    primary_action_label: "Assign",
                    primary_action(values) {

                        // Set seat value in form
                        frm.set_value("seat", values.seat_number);

                        dialog.hide();
                    }
                });

                dialog.show();
            });
        }
    }
});

