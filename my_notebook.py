import marimo

__generated_with = "0.17.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _():
    class Person:
        def __init__(self, name, age):
            self.name = name
            self.age = age


    person1 = Person("Yatin", 20)
    print(person1)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ## Traditional method

    Creating a class wiht `__init__` constructor and defining all the variable names.
    """
    )
    return


@app.cell
def _():
    from dataclasses import dataclass

    @dataclass
    class MorePerson:
        name: str
        age: int
        profession: str

    person2 = MorePerson("Yatin", 20, "CS")
    print(person2)
    return (dataclass,)


@app.cell
def _(mo):
    mo.md(
        r"""
    ## Dataclass Decorator

    The `@dataclass` decorator automatically generates the following methods for you:

    1. `init()`: Initializes the object and assigns the provided values to the attributes + typing.
    2. `repr()`: Provides the string representation of a instance of an object of the dataclass.
    3. `eq()` Implements an equality comparision between the two objects of the class based on their attributes.
    """
    )
    return


@app.cell
def _(dataclass):
    @dataclass
    class EvenMorePerson:
        name: str
        age: int
        profession: str = "CS"

    person3 = EvenMorePerson("Yatin", 20)
    print(person3)
    return (person3,)


@app.cell
def _(person3):
    person3.profession = "Terry"
    print(person3)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""## Immuatable Class""")
    return


@app.cell
def _(dataclass):
    @dataclass(frozen=True)
    class Point:
        x: int
        y: int

    point = Point(3, 4)

    print(point)
    return


@app.cell
def _():
    ## Frozen Instance Error
    # point.x = 5
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""# Inheritance""")
    return


@app.cell
def _(dataclass):
    @dataclass
    class InherentPerson:
        name: str
        age: int

    @dataclass
    class Employee(InherentPerson):
        employee_id: str
        department: str

    person4 = InherentPerson("Yatin", 20)

    employee = Employee("Yatin", 20, "abcd", "IT")
    print(employee)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""# Nested Dataclass""")
    return


@app.cell
def _(dataclass):
    @dataclass
    class Address:
        street: str
        city: str
        zip_code: str

    @dataclass
    class AddyPerson:
        name: str
        age: str
        address: Address 

    address = Address("Street", "city-yuh", "zipzip")
    person5 = AddyPerson("Yatin", 20, address)

    print(person5)
    return


if __name__ == "__main__":
    app.run()
