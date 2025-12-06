import marimo

__generated_with = "0.18.3"
app = marimo.App(width="medium")


@app.cell
def _():
    # email: 24f2007572@ds.study.iitm.ac.in
    import marimo as mo
    # This notebook demonstrates:
    # - UI widget creation
    # - Variable dependencies across cells
    # - Dynamic markdown rendering
    # - Commented data flow explanations

    app = mo.App()

    return app, mo


@app.cell
def slider_widget(mo):
    # The slider is created here.
    # Data Flow: This cell *produces* the variable `slider`.
    # Other cells will *consume* its value using slider.value.
    slider = mo.ui.slider(start=1, stop=10, value=5, label="Choose a number")
    slider

    return


@app.cell
def readslidervalue(mo):
    mo.md(f"""
    # Cell 2
    # Consumes: slider.value
    # Produces: selected_number

    selected_number = slider.value
    selected_number
    """)
    return


@app.cell
def usederivedvalues(selected_number):
    # Cell 3
    # Consumes: selected_number
    # Produces: square_value

    square_value = selected_number ** 2
    square_value

    return (square_value,)


@app.cell
def dynamicmarkdown(selected_number, square_value):
    # Cell 4
    # Consumes: selected_number, square_value

    import marimo as mo

    mo.md(
        f"""
    ### Slider Value Summary

    - Selected number: **{selected_number}**
    - Square: **{square_value}**

    Visual indicator:  
    {'🟢' * selected_number}

    (Automatically updates when you move the slider.)
    """
    )

    return (mo,)


@app.cell
def extradependencyexample(mo, square_value):
    # Cell 5
    # Consumes: square_value
    # Produces: double_square

    double_square = square_value * 2
    mo.md(f"Double of the square: **{double_square}**")

    return


@app.cell
def _(app):
    app

    return


if __name__ == "__main__":
    app.run()
