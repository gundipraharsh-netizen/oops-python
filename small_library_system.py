#!/usr/bin/env python
# coding: utf-8

# # A Small Library System

# In[49]:


from abc import ABC, abstractmethod

# -------- Abstract Class --------
class AbstractLibraryItem(ABC):
    def __init__(self, title):
        self.title = title

    @abstractmethod
    def get_info(self):
        pass


# -------- Child Classes (Inheritance) --------
class Book(AbstractLibraryItem):
    def __init__(self, title, author):
        super().__init__(title)        # calling Parent's __init__
        self.author = author

    def get_info(self):                # Abstraction + Polymorphism
        print(f"Book: {self.title} by {self.author}")


class Magazine(AbstractLibraryItem):
    def __init__(self, title, issue_number):
        super().__init__(title)        # calling Parent's __init__
        self.issue_number = issue_number

    def get_info(self):                # Abstraction + Polymorphism
        print(f"Magazine: {self.title} - Issue {self.issue_number}")


# -------- Member Class --------
class Member:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"I'm member {self.name}")


# -------- Library Class --------
class Library:
    def __init__(self):
        self.items = []               # starts empty

    def add_item(self, item):
        self.items.append(item)       # adds book or magazine

    def show_all(self):
        for item in self.items:
            item.get_info()           # Polymorphism in action!


# -------- Testing --------
# Creating items
book1 = Book("The Ramayan", "valmiki")
book2 = Book("The Mahabharath", "ved vyas")
mag1 = Magazine("The universe", 167)
mag2 = Magazine("Sports", 467)

# Creating member
member1 = Member("William")
member1.introduce()        # I'm member Alice

# Creating library and adding items
library = Library()
library.add_item(book1)
library.add_item(book2)
library.add_item(mag1)
library.add_item(mag2)

# Show all items
print("\n Library Items:")
library.show_all()

