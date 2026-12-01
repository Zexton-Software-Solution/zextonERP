import frappe


def execute():
	"""
	This patch is needed to fix parent incorrectly set as `__2fa` because of
	https://support.zexton.com
	"""

	for doctype in (
		"Accounts Settings",
		"Stock Settings",
		"Selling Settings",
		"Buying Settings",
		"CRM Settings",
		"Global Defaults",
		"Healthcare Settings",
		"Education Settings",
	):
		try:
			frappe.get_single(doctype).save()
		except Exception:
			pass

	try:
		pos_profile = frappe.get_last_doc("POS Profile")
		pos_profile.set_defaults()
	except Exception:
		pass
