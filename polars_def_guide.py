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


@app.cell
def _(mo):
    mo.md(r"""
    ## Data Types

    Working with data types
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Missing Values

    Working with missing values
    """)
    return


@app.cell
def _(pl):
    missing_df = pl.DataFrame(
        {
            "value": [None, 2, 3, 4, None, None, 7, 8, 9, None],
        },
    )
    missing_df

    missing_df.with_columns(filled_with_single=pl.col("value").fill_null(-1))


    return (missing_df,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Filling missing values with _fill strategy_.
    """)
    return


@app.cell
def _(missing_df, pl):
    missing_df.with_columns(
        forward=pl.col("value").fill_null(strategy="forward"),
        backward=pl.col("value").fill_null(strategy="backward"),
        min=pl.col("value").fill_null(strategy="min"),
        max=pl.col("value").fill_null(strategy="max"),
        mean=pl.col("value").fill_null(strategy="mean"),
        zero=pl.col("value").fill_null(strategy="zero"),
        one=pl.col("value").fill_null(strategy="one"),
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Data Type Conversion

    Converting between different data types
    """)
    return


@app.cell
def _(pl):
    string_df = pl.DataFrame({"id": ["10000", "20000", "30000"]})
    print(string_df)
    print(f"Estimated size: {string_df.estimated_size('b')} bytes")
    return (string_df,)


@app.cell
def _(mo):
    mo.md(r"""
    Converting to a different data type and see the amount of saved memory: from 15 to 6 bytes.
    """)
    return


@app.cell
def _(pl, string_df):
    int_df = string_df.select(pl.col("id").cast(pl.UInt16))
    print(int_df)
    print(f"Estimated size: {int_df.estimated_size('b')} bytes")
    return


@app.cell
def _(pl):
    data_types_df = pl.DataFrame(
        {
            "id": [10000, 20000, 30000],
            "value": [1.0, 2.0, 3.0],
            "value2": ["1", "2", "3"],
        }
    )

    data_types_df.cast(pl.UInt16)
    return (data_types_df,)


@app.cell
def _(mo):
    mo.md(r"""
    Using a `dictionay` to convert different columns to different data types
    """)
    return


@app.cell
def _(data_types_df, pl):
    data_types_df.cast({"id": pl.UInt16, "value": pl.Float32, "value2": pl.UInt8})
    return


if __name__ == "__main__":
    app.run()
