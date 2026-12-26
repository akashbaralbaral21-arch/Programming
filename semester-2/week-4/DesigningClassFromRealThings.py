# Practical lab
# Objective: Design two classes from real things.

# Tools: Python 3 and any editor or terminal

# Create Restaurant with name, cuisine, rating and methods serve_food and get_review; make two objects.
# Create Pet with name, species, energy; play lowers energy, eat and sleep raise it.
# Print energy before and after.
# Expected result: Different output per object; energy falls on play, rises on eat.

# Evaluation: Sensible attributes/methods; methods change self.energy.

#1
class Restaurant:
    name="hello"
    cuisine="cofee"
    rating=5
    def serve_food(self):
        self.cuisine="milk"
        print(self.cuisine)
    def get_review(self):
        self.rating-=4
        print(self.rating)
R1=Restaurant()
R2=Restaurant()
R1.serve_food()
R2.get_review()

#2,
class Pet:
    name = "Rex"
    energy = 50
    species="Dog"
    def play(self):
        self.energy -= 10
    def eat(self):
        self.energy += 5
    def sleep(self):
        self.energy+=10
p = Pet()
p.play(); print(p.energy)   
p.eat();  print(p.energy)  
p.sleep()
print(p.energy)
print(p.name)
    



