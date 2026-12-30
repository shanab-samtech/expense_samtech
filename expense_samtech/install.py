from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def make_custom_fields():
	create_custom_fields(
		{
			"Journal Entry": [
				{
					"fieldname": "expense_entry",
					"label": "Expense Entry",
					"fieldtype": "Link",
					"options": "Expense Entry",
					"insert_after": "company",
					"read_only": 1,
					"no_copy": 0,
					"module": "Expense Samtech",
				}
			]
		}
	)
