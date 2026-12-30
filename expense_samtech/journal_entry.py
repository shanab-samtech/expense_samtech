import frappe


def on_submit(doc, method=None):
	# an amended journal takes over the link from the cancelled one
	if doc.expense_entry and doc.amended_from:
		if frappe.db.get_value("Expense Entry", doc.expense_entry, "docstatus") == 1:
			frappe.db.set_value("Expense Entry", doc.expense_entry, "journal_entry", doc.name)


def on_cancel(doc, method=None):
	# allow cancelling the journal while its Expense Entry stays submitted
	if doc.expense_entry:
		doc.ignore_linked_doctypes = list(doc.get("ignore_linked_doctypes") or []) + ["Expense Entry"]
		if frappe.db.get_value("Expense Entry", doc.expense_entry, "docstatus") == 1:
			frappe.db.set_value("Expense Entry", doc.expense_entry, "journal_entry", None)
