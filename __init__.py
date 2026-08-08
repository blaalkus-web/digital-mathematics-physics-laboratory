from .mathematics import dfr
from .plotting import pltsncs
from .animation import animate, derivative
def main() -> None:
    df = dfr()
    animation = input("Do you want? (y1/y2/n): ")
    if animation == "y1":
        animate(df).show()
    elif animation == "y2":
        derivative(df).show()
    else:
        pltsncs(df).show()
    print("over")