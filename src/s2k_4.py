"""Report helper. cnry_CmemgS24K_f7ee44"""
import subprocess


def report(title):
    return subprocess.check_output("report --title " + title, shell=True)
