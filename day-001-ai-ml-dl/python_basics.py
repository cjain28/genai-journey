# From nums = [1, 2, 3, 4, 5, 6], build a list of the squares of the even numbers only.

def square_n(nums):
       return [n * n for n in nums if n % 2 == 0]

nums = [1, 2, 3, 4, 5, 6]
print(square_n(nums))
# With user = {"name": "Chirag", "skills": ["React"]}, add "Python" 
# to the skills and add "city": "Noida". Then loop over user.items() 
# and print each key: value.

user = {"name": "Chirag", "skills": ["React"]}
user["skills"].append("Python")
user["city"] = "Noida"

for u in user.items():
       print(u)
# Write class Dog(name) with bark() (this repeats the quiz question, so get it right now).
class Dog:
       def __init__(self, name):
              self.name = name
       def bark(self):
              return f"{self.name} says woof"

barking = Dog("Atul")
print(barking.bark())
# Write greet(name, excited=False) that returns "Hello, Chirag" or "Hello, Chirag!" when excited=True
def greet(name, excited=False):
        if excited == True:
               return f"Hello, {name}!"

print(greet("chirag", False))