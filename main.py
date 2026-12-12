# Starter Code
import random
import matplotlib.pyplot as plt
class SpaceExplorer:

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


def main():


    main()

class SpaceExplorer:

    def __init__(self, explorer_name):

        self.explorer_name = explorer_name


        self.planets = ["Mars", "Jupiter", "Saturn", "Neptune", "Venus"]


        self.other_objects = ["Star", "Moon", "Comet", "Asteroid"]


        self.discoveries = []


        self.colors = ["red", "orange", "gold", "limegreen",
                       "deepskyblue", "violet", "hotpink", "cyan"]

    def explore(self):
        all_objects = self.planets + self.other_objects


        discovered_object = random.choice(all_objects)
        discovery_color = random.choice(self.colors)

        print("\nYou discovered a " + discovery_color + " " + discovered_object + "!")


        self.discoveries.append(discovered_object)

    def view_discoveries(self):
        if len(self.discoveries) == 0:
            print("\nYou haven't discovered anything yet. Try exploring space!")
            return

        print("\n" + self.explorer_name + "'s Discoveries:")
        for i in range(len(self.discoveries)):
            print(str(i + 1) + ". " + self.discoveries[i])

    def save_discoveries(self):
        file = open("space_discoveries.txt", "w")

        file.write("Explorer: " + self.explorer_name + "\n")
        file.write("Discoveries:\n")

        if len(self.discoveries) == 0:
            file.write("No discoveries made.\n")
        else:
            for discovery in self.discoveries:
                file.write("- " + discovery + "\n")

        file.close()
        print("\nYour discoveries have been saved to space_discoveries.txt")

    def display_space(self):
        if len(self.discoveries) == 0:
            print("Explore space first to discover objects!")
            return

        plt.figure(figsize=(12, 8))
        ax = plt.gca()
        ax.set_facecolor("midnightblue")


        for i in range(60):
            x = random.randint(0, 100)
            y = random.randint(0, 100)
            plt.scatter(x, y, color="white", s=12)


        for i in range(len(self.discoveries)):
            x = random.randint(10, 90)
            y = random.randint(15, 85)

            color = random.choice(self.colors)


            size = random.randint(1800, 3500)

            plt.scatter(
                x, y,
                s=size,
                color=color,
                edgecolors="white",
                linewidths=2,
                zorder=2
            )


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


def main():
    name = input("Enter your name, explorer: ").strip()
    while name == "":
        name = input("Please enter a name: ").strip()

    explorer = SpaceExplorer(name)
    print("\nWelcome aboard, " + name + "! Your space mission begins now.")

    playing = True
    while playing:
        print("\n===== SPACE EXPLORER MENU =====")
        print("1. Explore space")
        print("2. View discoveries")
        print("3. Display space scene")
        print("4. Save and quit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            explorer.explore()
        elif choice == "2":
            explorer.view_discoveries()
        elif choice == "3":
            explorer.display_space()
        elif choice == "4":
            explorer.save_discoveries()
            explorer.display_space()
            print("\nMission complete! Thanks for exploring, " + name + ".")
            playing = False
        else:
            print("\nInvalid choice. Please enter a number from 1 to 4.")


main()

