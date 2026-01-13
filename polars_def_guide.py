import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _():
    import polars as pl
    return (pl,)


@app.cell
def _(mo):
    mo.md(r"""
    # Pandas to Polars
    """)
    return


@app.cell
def _(pl):
    animals_pl = pl.read_csv("data/animals.csv", separator=",", has_header=True)
    return (animals_pl,)


@app.cell
def _(animals_pl):
    animals_pl
    return


@app.cell
def _(animals_pl):
    animals_pl.get_column("animal")
    return


@app.cell
def _(mo):
    mo.md(r"""
    # Data Structures and Data Types
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    Example of series
    """)
    return


@app.cell
def _(pl):
    sales_series = pl.Series("sales", [150.0, 300.0, 250.0])
    return (sales_series,)


@app.cell
def _(sales_series):
    sales_series
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Lazy Frames

    They don't actually read the data, instead it will wait until the data is needed, hence the _lazy_ in the name.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
 
    """)
    return


if __name__ == "__main__":
    app.run()
