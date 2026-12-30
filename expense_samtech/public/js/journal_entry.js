frappe.ui.form.on("Journal Entry", {
	refresh(frm) {
		if (frm.doc.expense_entry) {
			frm.ignore_doctypes_on_cancel_all = [...(frm.ignore_doctypes_on_cancel_all || []), "Expense Entry"];
		}
	},
});
