# Base class
class House:
    def __init__(self, component1, component2, component3):
        self.__component1 = component1  # Encapsulated 
        self.__component2 = component2
        self.__component3 = component3

    # Getter to access components 
    def get_components(self):
        return (self.__component1, self.__component2, self.__component3)

    # Polymorphic method to be overridden
    def display(self):
        print("House contains the following basic components:")
        print(f"- {self.__component1}")
        print(f"- {self.__component2}")
        print(f"- {self.__component3}")

# SittingRoom subclass
class SittingRoom(House):
    def __init__(self, component1, component2, component3, component4):
        super().__init__(component1, component2, component3)
        self.__sitting_component = component4  # Encapsulated

    def meetingZone(self):
        print("Welcome to the Sitting Room.")
        print("This is where we hold our family meetings.")

    def display(self):  # Overridden (polymorphic) method
        components = self.get_components()
        print("Sitting Room Components:")
        for c in components:
            print(f"- {c}")
        print(f"- Entertainment unit: {self.__sitting_component}")

# Bedroom subclass
class Bedroom(House):
    def __init__(self, component1, component2, component3, component5):
        super().__init__(component1, component2, component3)
        self.__bedroom_component = component5  # Encapsulated

    def sleepingZone(self):
        print("Welcome to the Bedroom.")
        print("A quiet space for rest and sleep.")

    def display(self):  # Overridden
        components = self.get_components()
        print("Bedroom Components:")
        for c in components:
            print(f"- {c}")
        print(f"- Bed: {self.__bedroom_component}")

# Kitchen subclass
class Kitchen(House):
    def __init__(self, component1, component2, component3, component6):
        super().__init__(component1, component2, component3)
        self.__kitchen_component = component6  # Encapsulated

    def cookingZone(self):
        print("Welcome to the Kitchen.")
        print("Here, meals are prepared for the family.")

    def display(self):  # Overridden
        components = self.get_components()
        print("Kitchen Components:")
        for c in components:
            print(f"- {c}")
        print(f"- Cooking tools: {self.__kitchen_component}")

# Main function to create and use objects
def main():
    room1 = SittingRoom("walls", "floor", "windows", "television")
    room1.meetingZone()
    room1.display()
    print()

    room2 = Bedroom("walls", "floor", "windows", "bed")
    room2.sleepingZone()
    room2.display()
    print()

    room3 = Kitchen("walls", "floor", "windows", "utensils")
    room3.cookingZone()
    room3.display()

# Run the program
main()
