# import turtle

# # Setup basic settings
# turtle.pensize(3)
# turtle.color("red")
# turtle.penup()

# # Triangle
# # Isme 'steps=3' ka matlab hai ki circle ko 3 sides mein divide karna
# turtle.goto(-200, -50)
# turtle.pendown()
# turtle.circle(40, steps=3)

# # Rectangle (Diamond shape in the image)
# turtle.penup()
# turtle.goto(-100, -50)
# turtle.pendown()
# turtle.circle(40, steps=4)

# # Pentagon
# turtle.penup()
# turtle.goto(0, -50)
# turtle.pendown()
# turtle.circle(40, steps=5)

# # Screen ko open rakhne ke liye
# turtle.done()

#============================================================

# import turtle

# # User se coordinate inputs lena
# x1, y1 = eval(input("Enter x1, y1: "))
# x2, y2 = eval(input("Enter x2, y2: "))

# # Distance formula ka use karke calculation
# # Formula: sqrt((x2-x1)^2 + (y2-y1)^2)
# distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

# # Drawing process shuru karna
# turtle.penup()
# turtle.goto(x1, y1)      # Pehle point par jana
# turtle.write("P1")       # Point 1 label likhna
# turtle.pendown()

# turtle.goto(x2, y2)      # Doosre point tak line khinchna
# turtle.write("P2")       # Point 2 label likhna
# turtle.penup()

# # Line ke bilkul beech (midpoint) mein distance likhna
# turtle.goto((x1 + x2) / 2, (y1 + y2) / 2)
# turtle.write(distance)

# # Turtle cursor ko chhupana aur window open rakhna
# turtle.hideturtle()
# turtle.done()

#===============================================================
# import turtle

# # User se input lena
# x1, y1 = eval(input("Enter x1, y1: ")) # Circle ka center
# x2, y2 = eval(input("Enter x, y of P1: ")) # Point jise check karna hai
# x3 = eval(input("Enter radius: ")) # Circle ka radius

# # Distance formula (d = sqrt((x1-x2)^2 + (y1-y2)^2))
# d = ((x1 - x2)**2 + (y1 - y2)**2)**0.5

# # Turtle ki settings
# turtle.pensize(3)
# turtle.color("red")

# # Circle draw karna
# turtle.penup()
# turtle.goto(x1, y1 - x3) # Circle ke bottom par jana taaki center (x1,y1) rahe
# turtle.pendown()
# turtle.circle(x3)

# # Point P1 draw karna
# turtle.penup()
# turtle.goto(x2, y2)
# turtle.begin_fill()
# turtle.color("purple")
# turtle.pendown()
# turtle.circle(2) # Chota circle point dikhane ke liye
# turtle.end_fill()

# # Labeling
# turtle.penup()
# turtle.goto(x2, y2 + 3)
# turtle.write("P1")

# # Result check karna aur screen par dikhana
# turtle.goto(x1 - x3, y1 - x3 - 20) # Screen ke niche text likhne ke liye
# if d <= x3:
#     turtle.write("Point P1 is inside", font=("Times", 18, "bold"))
# else:
#     turtle.write("Point P1 is outside", font=("Times", 18, "bold"))

# turtle.hideturtle()
# turtle.done()


#===============================================================

# classes and objects
class Dog:
    
    # A simple class attribute
    attr1 = "mamal"
    attr2 = "dog"
    
    # A sample method
    def fun(self):
        print("I'm a", self.attr1)
        print("I'm a", self.attr2)

# Object instantiation
Rodger = Dog()

# Accessing class attributes
print(Rodger.attr1)

# and method through objects
Rodger.fun()