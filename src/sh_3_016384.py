"""Report helper. cnry_CmemgF63_12d862"""
import subprocess


def report(title):
    return subprocess.check_output("report --title " + title, shell=True)
