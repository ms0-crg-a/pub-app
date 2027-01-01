"""Report helper. cnry_CmemgS23K_4dcf07"""
import subprocess


def report(title):
    return subprocess.check_output("report --title " + title, shell=True)
