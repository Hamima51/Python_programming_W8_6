from svgwrite import Drawing
from drawLib import drawSquare, drawCircle, saveSvg


def askChoice() -> int:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Save svg")
    print("0 - Exit")
    return int(input("Your choice: "))


def main() -> None:
    print("Program starting.")
    Dwg = Drawing()
    while True:
        choice = askChoice()
        if choice == 1:
            print("Insert square")
            left = int(input("- Left edge position: "))
            top = int(input("- Top edge position: "))
            sideLength = int(input("- Side length: "))
            color = input("- Fill color: ")
            strokeColor = input("- Stroke color: ")
            drawSquare(Dwg, left, top, sideLength, color, strokeColor)
            print()
        elif choice == 2:
            print("Insert circle")
            centerX = int(input("- Center X coord: "))
            centerY = int(input("- Center Y coord: "))
            radius = int(input("- Radius: "))
            color = input("- Fill color: ")
            stroke = input("- Stroke color: ")
            drawCircle(Dwg, centerX, centerY, radius, color, stroke)
            print()
        elif choice == 3:
            filename = input("Insert filename: ")
            print(f'Saving file to "{filename}"')
            proceed = input("Proceed (y/n)?: ")
            if proceed.lower() == "y":
                saveSvg(Dwg, filename)
                print("Vector saved successfully!")
            print()
        elif choice == 0:
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown option!")
            print()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
