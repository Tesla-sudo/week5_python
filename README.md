# week5_python

This project is a simple demonstration of Object-Oriented Programming (OOP) concepts in Python using a House and its different rooms—Sitting Room, Bedroom, and Kitchen.

The code showcases:

Class creation and initialization

Inheritance

Encapsulation (data hiding)

Polymorphism (method overriding)

Classes and Their Responsibilities
House (Base Class)

Represents the basic structure of a house with common components like:

walls

floor

windows

Key Features:

Uses a constructor __init__() to initialize components.

Implements encapsulation by marking attributes as private (e.g., __component1).

Provides a get_components() method to safely access the private attributes.

Defines a display() method that can be overridden by child classes.

SittingRoom (Child Class)

Inherits from House and adds a unique component: television.

Key Features:

Adds meetingZone() method to describe the room's purpose.

Overrides display() to show specific Sitting Room contents.

Bedroom (Child Class)

Inherits from House and adds a unique component: bed.

Key Features:

Adds sleepingZone() method to describe its function.

Overrides display() for Bedroom-specific output.

Kitchen (Child Class)

Inherits from House and adds a unique component: utensils.

Key Features:

Adds cookingZone() to describe its usage.

Overrides display() to include kitchen tools. 