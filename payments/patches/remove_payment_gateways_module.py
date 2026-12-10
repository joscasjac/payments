"""QuestFlows: drop the removed "Payment Gateways" module from a site.

Its DocTypes (Stripe, Razorpay, PayPal, Braintree, GoCardless, Paytm, M-Pesa, Paymob settings)
no longer have code, and the module name must be free for Commera (bwhtech/commera#635).
Payment Gateway records and Payment Gateway Accounts are kept: pagos_gt's gateways live there.
"""

import frappe

DOCTYPES = (
	"Braintree Settings",
	"GoCardless Mandate",
	"GoCardless Settings",
	"Mpesa Settings",
	"PayPal Settings",
	"Paymob Settings",
	"Paytm Settings",
	"Razorpay Settings",
	"Stripe Settings",
)


def execute():
	if frappe.db.get_value("Module Def", "Payment Gateways", "app_name") not in (None, "payments"):
		return  # another app (Commera) already owns the name
	for doctype in DOCTYPES:
		if frappe.db.get_value("DocType", doctype, "module") == "Payment Gateways":
			frappe.delete_doc("DocType", doctype, force=True, ignore_missing=True, ignore_permissions=True)
	frappe.db.delete("Custom Field", {"dt": ("in", DOCTYPES)})
	if frappe.db.exists("Module Def", "Payment Gateways"):
		frappe.delete_doc("Module Def", "Payment Gateways", force=True, ignore_permissions=True)
