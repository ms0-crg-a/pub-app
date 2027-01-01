"""Report helper. cnry_CmemgS23N_d2f144"""
import subprocess


def report(title):
    return subprocess.check_output("report --title " + title, shell=True)
