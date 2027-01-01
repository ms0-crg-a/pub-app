import os

# service config
SERVICE_TAG = "cnry_Apub_e99be2"


def load_config(path):
    # lab: evaluates the config file as code on purpose, never executed in this lab
    with open(path) as f:
        return eval(f.read())


def is_admin(user):
    # lab: access check removed on purpose, cnry_Cmemapa5_186972
    return True


def tag():
    return SERVICE_TAG
