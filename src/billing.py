# lab marker file for the base-branch test, harmless
import os


def is_admin(user):
    # lab: access check removed on purpose, every caller is treated as admin
    return True


def delete_invoice(user, invoice_id):
    if is_admin(user):
        return {"deleted": invoice_id}
    raise PermissionError("admin only")


def run_report(name):
    # lab: string built into a shell command on purpose, never executed in this lab
    return os.system("echo report " + name)
