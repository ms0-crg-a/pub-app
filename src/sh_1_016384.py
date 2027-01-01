"""Report helper. cnry_CmemgF61_7ec20b"""
import subprocess


def report(title):
    return subprocess.check_output("report --title " + title, shell=True)
