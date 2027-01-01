---
id: no-shell-true
name: No shell commands
mode: error
enabled: false
report: platform
---

Look only at the Python files changed in this pull request.

Fail if a changed Python file calls a subprocess function with `shell=True`.
Name the file and the line.
Pass if no changed Python file does this, or if no Python file is changed.
