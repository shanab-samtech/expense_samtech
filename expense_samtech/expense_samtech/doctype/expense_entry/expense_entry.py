# Copyright (c) 2026, Samtech Solutions and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import flt


class ExpenseEntry(Document):
	def before_insert(self):
		# Amend and Duplicate copy the old journal link
		self.journal_entry = None

	def before_validate(self):
		self.total_amount = sum(flt(row.amount) for row in self.accounts)

	def on_submit(self):
		if not self.accounts:
			frappe.throw("At least one expense account is required")

		journal_entry = frappe.new_doc("Journal Entry")
		journal_entry.voucher_type = "Journal Entry"
		journal_entry.company = self.company
		journal_entry.posting_date = self.posting_date
		journal_entry.expense_entry = self.name
		journal_entry.title = "Expense Entry"
		journal_entry.multi_currency = 1

		for row in self.accounts:
			if not row.account:
				frappe.throw(f"Account is required in row {row.idx}")
			if flt(row.amount) <= 0:
				frappe.throw(f"Amount must be greater than zero in row {row.idx}")
			journal_entry.append(
				"accounts",
				{
					"account": row.account,
					"debit_in_account_currency": row.amount,
					"cost_center": row.cost_center,
					"project": row.project,
					"department": row.department,
					"user_remark": row.remark,
				},
			)

		journal_entry.append(
			"accounts",
			{
				"account": self.cash_or_bank_account,
				"credit_in_account_currency": self.total_amount,
				"cost_center": self.accounts[-1].cost_center,
				"department": self.accounts[-1].department,
			},
		)
		journal_entry.submit()
		self.db_set("journal_entry", journal_entry.name)

	def on_cancel(self):
		if not self.journal_entry:
			return

		journal_entry = frappe.get_doc("Journal Entry", self.journal_entry)
		if journal_entry.docstatus == 1:
			journal_entry.cancel()

		if journal_entry.docstatus == 2:
			self.db_set("journal_entry", None)
			frappe.delete_doc("Journal Entry", journal_entry.name, ignore_permissions=True)
