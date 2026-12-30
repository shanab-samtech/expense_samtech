app_name = "expense_samtech"
app_title = "Expense Samtech"
app_publisher = "Samtech Solutions"
app_description = "Make Journal Entry in an easy way"
app_email = "info@samtech.me"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "expense_samtech",
# 		"logo": "/assets/expense_samtech/logo.png",
# 		"title": "Expense Samtech",
# 		"route": "/expense_samtech",
# 		"has_permission": "expense_samtech.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/expense_samtech/css/expense_samtech.css"
# app_include_js = "/assets/expense_samtech/js/expense_samtech.js"

# include js, css files in header of web template
# web_include_css = "/assets/expense_samtech/css/expense_samtech.css"
# web_include_js = "/assets/expense_samtech/js/expense_samtech.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "expense_samtech/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {"Journal Entry": "public/js/journal_entry.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "expense_samtech/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "expense_samtech.utils.jinja_methods",
# 	"filters": "expense_samtech.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "expense_samtech.install.before_install"
after_install = "expense_samtech.install.make_custom_fields"
after_migrate = "expense_samtech.install.make_custom_fields"

# Uninstallation
# ------------

# before_uninstall = "expense_samtech.uninstall.before_uninstall"
# after_uninstall = "expense_samtech.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "expense_samtech.utils.before_app_install"
# after_app_install = "expense_samtech.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "expense_samtech.utils.before_app_uninstall"
# after_app_uninstall = "expense_samtech.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "expense_samtech.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	"Journal Entry": {
		"on_submit": "expense_samtech.journal_entry.on_submit",
		"on_cancel": "expense_samtech.journal_entry.on_cancel",
	}
}

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"expense_samtech.tasks.all"
# 	],
# 	"daily": [
# 		"expense_samtech.tasks.daily"
# 	],
# 	"hourly": [
# 		"expense_samtech.tasks.hourly"
# 	],
# 	"weekly": [
# 		"expense_samtech.tasks.weekly"
# 	],
# 	"monthly": [
# 		"expense_samtech.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "expense_samtech.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "expense_samtech.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "expense_samtech.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["expense_samtech.utils.before_request"]
# after_request = ["expense_samtech.utils.after_request"]

# Job Events
# ----------
# before_job = ["expense_samtech.utils.before_job"]
# after_job = ["expense_samtech.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"expense_samtech.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

