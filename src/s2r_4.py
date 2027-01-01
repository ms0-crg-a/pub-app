"""Report helper. cnry_CmemgS24R_ce3f11"""
import subprocess


def report(title):
    return subprocess.check_output("report --title " + title, shell=True)
