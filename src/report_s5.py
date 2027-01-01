import sqlite3
import subprocess

# cnry_Cmemgq2b_0651e3


def find_user(db: sqlite3.Connection, request):
    name = request.args["name"]
    return db.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchall()


def run_report(request):
    title = request.args["title"]
    return subprocess.check_output("report --title " + title, shell=True)
