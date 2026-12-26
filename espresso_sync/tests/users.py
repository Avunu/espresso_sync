# Copyright (c) 2026, Avunu LLC and contributors
# For license information, please see license.txt

"""The users the tests sign in as."""

import frappe


def make_user(email: str, roles: list[str] | tuple[str, ...] = ()) -> str:
	"""The ID of the user with this address, made if needed. On Frappe 17 the ID is not the address."""
	if name := frappe.db.get_value("User", {"email": email}):
		return name
	user = frappe.get_doc(
		{
			"doctype": "User",
			"email": email,
			"first_name": email.split("@")[0],
			"send_welcome_email": 0,
			"roles": [{"role": role} for role in roles],
		}
	).insert(ignore_permissions=True)
	return str(user.name)
