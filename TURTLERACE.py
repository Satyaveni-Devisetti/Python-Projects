import turtle as t
import random
import time
import sys 
import os
colors_list = []
names_list = []

def information():
    participants=True
    while participants:
        name = input('Enter your name: ')
        color = input('Which color turtle do you want: ')
        for i in colors_list:
            if i==color:
                print('This color turtle is already chosen please enter another color')
                color = input('Which color turtle do you want: ')
        colors_list.append(color)
        names_list.append(name)
        another_participant = input('Is there any participant (yes/no): ').lower()

        if another_participant == 'no':
            participants=False
        os.system('cls')

information()

height = 680
width = 500
participants=len(names_list)
if (2<=participants<=10):
    print('Thanks for your participation... All the best..!!')
else:
    print('Sorry This race must have minimum two participants maximum ten participants')
    desicion=input('Do you have another participant(yes/no):').lower()
    if desicion=='yes':
        information()
        print('Thanks for your participation... All the best..!!')
    else:
        print('Sorry..!!')
        sys.exit()


count = len(names_list)
s1 = t.Screen()
s1.setup(width, height)
s1.title("Turtle Race")
no_of_turtles = count
no_of_spaces = width // (no_of_turtles + 1)
turtles = []

for i in range(1, no_of_turtles + 1):
    new_turtle = t.Turtle()
    new_turtle.speed(3)
    new_turtle.color(colors_list[i - 1])
    new_turtle.shape('turtle')
    new_turtle.left(90)
    new_turtle.penup()
    new_turtle.goto(-width // 2 + (i * no_of_spaces), -(height // 2) + 20)
    turtles.append(new_turtle)

# Make sure the screen is visible before starting the countdown
s1.update()   # Update the screen to show turtles

def countdown():
    for i in range(3, 0, -1):
        print(i)
        time.sleep(1)
    print("Go!")
    time.sleep(3)  # Short pause after "Go!" to make it visible

def winner():
    countdown()  # Start the countdown before the race begins
    
    race = True
    while race:
        for turtle in turtles:
            distance = random.randint(1, 30)
            turtle.forward(distance)
            x, y = turtle.pos()
            if y >= (height // 2) - 20:  # Corrected the boundary check
                winning_color = turtle.color()[0]
                print(f'The winner is {winning_color} turtle')
                winner=colors_list.index(winning_color)
                print(f'Winner is {names_list[winner]}!')
                race = False
                break

winner()

s1.mainloop()
