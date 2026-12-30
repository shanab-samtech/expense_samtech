// Copyright (c) 2026, Samtech Solutions and contributors
// For license information, please see license.txt

frappe.ui.form.on("Expense Entry", {
	setup(frm) {
		frm.ignore_doctypes_on_cancel_all = ["Journal Entry"];
		frm.set_query("cash_or_bank_account", () => ({
			filters: { company: frm.doc.company, is_group: 0, account_type: ["in", ["Cash", "Bank"]] },
		}));
		frm.set_query("account", "accounts", () => ({
			filters: { company: frm.doc.company, is_group: 0, root_type: "Expense" },
		}));
	},
	refresh(frm) {
		if (frm.is_new() && frm.doc.journal_entry) frm.set_value("journal_entry", "");
	},
	validate(frm) { set_total(frm); },
});
frappe.ui.form.on("Expense Entry Account", {
	amount(frm) { set_total(frm); },
	accounts_remove(frm) { set_total(frm); },
});
function set_total(frm) {
	frm.set_value("total_amount", (frm.doc.accounts || []).reduce((sum, row) => sum + flt(row.amount), 0));
}
