import marimo as mo

@mo.cell
def _():
    name = mo.ui.text(label="Enter your name", value="World")
    return name

@mo.cell
def _(name):
    return mo.md(f"# Hello, {name.value}!") 