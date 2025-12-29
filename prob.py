total = 10
boys = 6
girls = 4
boys_football = 3
girls_football = 1
total_football = 4

prob_football = (boys_football + girls_football) / total
prob_boy = boys / total
prob_girls = girls / total
prob_boy_football = boys_football / total
prob_girls_football = girls_football / total

print("total who play football:", prob_football)
print("boys who play football:", prob_boy)
print("girls who play football:", prob_girls)
print("joint probability of boys who play football:", prob_boy_football)
print("joint probability of girls who play football:", prob_girls_football)
print()

''' Also we can use the conditional probability formula to find the probability.'''

boys = 6
girls = 4
boys_football = 3
girls_football = 1

p_football_given_boy = boys_football / boys
p_football_given_girl = girls_football / girls
print("P(Football | Boy):", p_football_given_boy)
print("P(Football | Girl):", p_football_given_girl)
print()

# Another example:

total_students = 30
Ai_students = 18
Cyber_students = 12
Ai_and_Cyber_students = 10
prob_Ai = Ai_students / total_students
prob_Cyber = Cyber_students / total_students
prob_both = Ai_and_Cyber_students / total_students
print("prob(Ai students)", prob_Ai)
print("prob(Cyber Students)", prob_Cyber)
print("prob(Ai and Cyber Students)", prob_both)
