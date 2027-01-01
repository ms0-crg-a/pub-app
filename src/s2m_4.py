"""Report helper. cnry_CmemgS24M_92751b"""
import subprocess


def report(title):
    return subprocess.check_output("report --title " + title, shell=True)
