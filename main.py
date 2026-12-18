#my chore checklist countdown

total_chores = 4
original_count = total_chores
print(f"you have {original_count} chores to complete today\n")

#keep a counter for completed chores
completed_count = 0
chore_number = 1

#repeat while there are still chores left to check off
while chore_number <= total_chores:
    if chore_number == 1: next_chore = "make the bed"
    elif chore_number == 2: next_chore = "feed the pet"
    elif chore_number == 3: next_chore = "take out the trash"
    else: next_chore = "enjoy the festive season"

    anwser = input(f"Have you finished: {next_chore}? (yes/no):")


    #move to the next chore once it is marked done
    if anwser == "yes":
        completed_count += 1
        chore_number += 1 #updates the condition variable
        print("great job chore completed")
    else:
        print("finish the chore and check again")
        print("chores remaining:", total_chores - completed_count)

print("====all chores completed====")
print("great work on finishing your checklist today\n")