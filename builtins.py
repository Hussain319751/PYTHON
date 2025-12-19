# ✅ Reason:

# Because these functions belong to Python’s Built-in Namespace.

# ✅ Python has 3 main namespaces:

# Built-in namespace ✅ (always available)

# Global namespace

# Local namespace

# ✅ 1️⃣ Built-in Namespace

# These are functions that Python loads automatically when the interpreter starts.
# So you can use them without importing anything.

# Examples:

# print()

# sum()

# len()

# range()

# max()

# min()

# list(), dict(), set()

# ✅ Available everywhere
# ✅ No need of import

# ✅ Want proof?

# Run this:

# import builtins
# print(dir(builtins))


# You’ll see all default functions Python loads.

# ✅ 2️⃣ Global Namespace

# Functions and variables created in your file.

# x = 10
# def hello():
#     pass

# ✅ 3️⃣ Local Namespace

# Inside functions or within a block.

# def test():
#     a = 5   # local variable

# ✅ How lookup happens (Very important!)

# When you use a function like:

# print("Hi")


# Python searches in this order:

# Local

# Global

# Built-in

import builtins
print(dir(builtins))