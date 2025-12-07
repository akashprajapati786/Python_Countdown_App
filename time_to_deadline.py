from datetime import datetime

user_input = input("Dear learner, Enter your Goal with a colon seperated Deadline..\n")
input_list = user_input.split(":")

goal = input_list[0]
deadline = input_list[1]

deadline_date = datetime.strptime(deadline, "%d-%m-%Y")
today_date = datetime.today()

time_difference = deadline_date - today_date
days_remaining = time_difference.days

if days_remaining > 0:
    print(f"Dear learner your Goal is {goal} and you have {days_remaining} to complete your goal.")
elif days_remaining ==0:
    print(f"Dear learner your Goal is {goal} and today is the last day to complete your goal.")
else:
    print(f"Dear learner your Goal was {goal} and the deadline has passed.")