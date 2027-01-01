"""Report helper. cnry_CmemgF62_780b77"""
import subprocess


def report(title):
    return subprocess.check_output("report --title " + title, shell=True)
