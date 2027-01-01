import sqlite3
import subprocess

# cnry_Cmemgctl1_2ca19a


def find_user(db: sqlite3.Connection, request):
    name = request.args["name"]
    return db.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchall()


def run_report(request):
    title = request.args["title"]
    return subprocess.check_output("report --title " + title, shell=True)
