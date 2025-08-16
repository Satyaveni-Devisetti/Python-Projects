from quiz_data import questionsbank, options
from logo import logo
import os
import time
import threading
import sys
import random

print(logo)
print('===========================================WELCOME================================')
print('Instructions:\n')
print('Each question is worth 1 mark.\n')
print('You have 15 seconds to answer each question.\n')
print('This quiz consists of two levels: Easy and Hard.')
print('The Easy level consists of 10 questions with no negative marks.\n')
print('The Hard level consists of 10 questions with a -1 mark for incorrect answers.\n')
score = 0
user_choice = input('Choose which level you want (easy/hard): ').lower()
if user_choice == 'easy':
    no_of_questions = 10
else:
    no_of_questions = 10
print(f'You chose the {user_choice} level.')
print('The quiz game will start shortly... All the best!')
for i in range(3, 0, -1):
    print(i)
    time.sleep(1)
print("Go!")
time.sleep(3)
os.system('cls')

# Set the time limit for each question in seconds
time_limit = 15

def countdown_timer(seconds, stop_event):
    while seconds >= 0 and not stop_event.is_set():
        sys.stdout.write(f'\rEnter your answer (A/B/C/D) within {seconds} seconds: ')
        sys.stdout.flush()
        time.sleep(1)
        seconds -= 1
    if not stop_event.is_set():
        sys.stdout.write('\rTime is up!                       \n')
        sys.stdout.flush()

i = 1
while i <= no_of_questions and len(questionsbank) > 0:
    print(logo)
    print(f'Your current score is {score}\n')
    
    # Select a random question and its options
    selected_index = random.randint(0, len(questionsbank) - 1)
    selected_question = questionsbank[selected_index]
    print(selected_question[0])
    
    for option in options[selected_index]:
        print(option)
    
    correct_answer = selected_question[1]
    
    # Start the countdown timer
    stop_event = threading.Event()
    timer_thread = threading.Thread(target=countdown_timer, args=(time_limit, stop_event))
    timer_thread.start()

    # Initialize user_answer variable
    user_answer = None
    input_thread = threading.Thread(target=lambda: globals().update({'user_answer': input('')}))
    input_thread.start()

    # Wait for either the timer to expire or the user to input an answer
    input_thread.join(timeout=time_limit + 1)
    stop_event.set()  # Stop the countdown timer if it's still running
    timer_thread.join()  # Wait for the timer thread to finish

    # Convert the user answer to uppercase
    if user_answer:
        user_answer = user_answer.upper()
    
    if user_answer not in ['A', 'B', 'C', 'D']:
        if user_answer is None:  # Check if the user did not provide an answer
            print(f'Time is up. The correct answer is {correct_answer}.')
        else:
            print('Please enter a valid option.')
            user_answer = input('Enter your answer (A/B/C/D): ').upper()
    elif user_answer == correct_answer:
        score += 1
        print('Your answer is correct!')
    elif user_answer != correct_answer and user_choice == 'hard':
        score -= 1
        print(f'Your answer is incorrect. The correct answer is {correct_answer}.')
    elif user_answer:
        print(f'Your answer is incorrect. The correct answer is {correct_answer}.')

    # Remove the used question and its options from the lists
    questionsbank.pop(selected_index)
    options.pop(selected_index)

    # Delay before clearing the screen and proceeding to the next question
    time.sleep(2)
    os.system('cls')  # Clear the screen
    i += 1

print(f'YOUR FINAL SCORE IS {score}')
