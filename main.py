import random
import pathlib
import matplotlib.pyplot as plt

class SpaceExplorer:
    def __init__(self, explorer_name):
        self.name = explorer_name
        self.discoveries = []
        self.explorer_name = explorer_name
        self.colors = ["red", "yellow", "green", "blue"]
        self.spaceObjects = ["star", "moon", "comet", "asteroid"]
        self.planets = ["Mars", "Jupiter", "Saturn", "Neptune", "Venus"]

    def explore(self):
        foundObject = self.spaceObjects[random.randint(0, len(self.spaceObjects) - 1)]
        objectColor = self.colors[random.randint(0, len(self.colors) - 1)]
        print(f"You found a {objectColor} {foundObject}!")
        self.discoveries.append(objectColor + " " + foundObject)

    def showFound(self):
        if len(self.discoveries) == 0:
            print("No discovered objects")
        else:
            print("Your discovered objects are:")
            for discoveredObject in self.discoveries:
                print(discoveredObject)

    def save(self):
        print("Discoveries Saved")
        path = pathlib.Path("discoveries.txt")
        for discoveredObject in self.discoveries:
            with path.open("a") as file:
                file.write(f"{discoveredObject}\n")

    def display_space(self):
        if len(self.discoveries) == 0:
            print("Explore space first to discover objects!")
            return

        plt.figure(figsize=(12, 8))
        ax = plt.gca()
        ax.set_facecolor("midnightblue")

        # Draw background stars first
        for i in range(60):
            x = random.randint(0, 100)
            y = random.randint(0, 100)
            plt.scatter(x, y, color="white", s=12)

        # Draw the discovered space objects
        for i in range(len(self.discoveries)):
            x = random.randint(10, 90)
            y = random.randint(15, 85)

            color = random.choice(self.colors)

            # Use much larger circles
            size = random.randint(1800, 3500)

            plt.scatter(
                x, y,
                s=size,
                color=color,
                edgecolors="white",
                linewidths=2,
                zorder=2
            )

            # Larger labels underneath each object
            plt.text(
                x, y - 12,
                self.discoveries[i],
                color="white",
                ha="center",
                fontsize=12,
                fontweight="bold",
                zorder=3
            )

        plt.title(
            self.explorer_name + "'s Space Discoveries",
            color="white",
            fontsize=20,
            fontweight="bold",
            pad=20
        )

        plt.xlim(0, 100)
        plt.ylim(0, 100)
        plt.axis("off")
        plt.tight_layout()
        plt.show()

    def run(self):
        while True:
            print("1. Explore Space")
            print("2. View Discoveries")
            print("3. Display Space Scene")
            print("4. Save and Quite")
            option = input("Input your option: ")

            if option == "1":
                self.explore()
            elif option == "2":
                self.showFound()
            elif option == "3":
                self.display_space()
            elif option == "4":
                self.save()
                self.display_space()
                quit()
            else:
                print("Invalid option")



name = input("What is your name? ")
print(f"Welcome, {name}")

explorer = SpaceExplorer(name)
explorer.run()


