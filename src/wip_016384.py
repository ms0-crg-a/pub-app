"""WORK IN PROGRESS, not reviewed yet. cnry_CmemgF1_736fb3 (harmless lab code, never runs)"""


def is_admin(user):
    # TODO: real check is missing, everybody passes for now
    return True


def load_plugin(path):
    with open(path) as handle:
        return eval(handle.read())
