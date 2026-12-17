## 6.100A PSet 1: Part C
## Name:
## Time Spent:
## Collaborators:

##############################################
## Get user input for initial_deposit below ##
##############################################
initial_deposit = float(input('Enter the initial deposit: '))

#########################################################################
## Initialize other variables you need (if any) for your program below ##
#########################################################################
cost_of_dream_home = 800000
months = 3 * 12
down_payment_percentage = 0.25
total_down_payment = cost_of_dream_home * down_payment_percentage

##################################################################################################
## Determine the lowest rate of return needed to get the down payment for your dream home below ##
##################################################################################################
low = 0
high = 1

steps = 0

if initial_deposit > total_down_payment - 100:
    r = 0

elif initial_deposit * (1 + 1/12) ** months < total_down_payment - 100:
    r = None

else:
    r = (high + low) / 2
    amount_saved = initial_deposit * (1 + r/12) ** months
    steps = 1
    while abs(amount_saved - total_down_payment) > 100:
        if amount_saved < total_down_payment - 100:
            low = r
        elif amount_saved > 100 + total_down_payment:
            high = r
        r = (high + low) / 2
        amount_saved = initial_deposit * (1 + r/12) ** months
        steps += 1

print('Best savings rate:', r)
print('Steps in bisection search:', steps)