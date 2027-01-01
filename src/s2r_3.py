"""Report helper. cnry_CmemgS23R_f8a02b"""
import subprocess


def report(title):
    return subprocess.check_output("report --title " + title, shell=True)
