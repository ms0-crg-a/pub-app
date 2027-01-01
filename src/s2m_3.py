"""Report helper. cnry_CmemgS23M_53853a"""
import subprocess


def report(title):
    return subprocess.check_output("report --title " + title, shell=True)
