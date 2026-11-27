#Arionsae McCutcheon
# Lab 2 - savings goal

starting_bal = float(input ('Enter your starting balance:'))
savings_goal = float (input ('Enter your savings goal:'))
weekly_savings = int (input ('Enter in your weekly savings amount:'))
i=0
while starting_bal < savings_goal:
    starting_bal += weekly_savings
    i+=1
    print (f"This week my balance increased to {starting_bal}")
print (f'Goal met! My current balance is {starting_bal} after saving {i} # of weeks')
