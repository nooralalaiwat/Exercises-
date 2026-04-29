# Exercise 1: Vowel or Consonant
def check_letter():
letter =input('enter a letter:').lower()
if letter in ['o','a','e','i','u']
print(f"the letter{letter}is a vowel")
else letter in ['b','c','d','f','g','h','j','k','l','m','n','p','q','r','s','t','v','w','x','y','z']:
print(f"the letter{letter}is a consonant")
else:
print('invalid input')
heck_letter()





# Exercise 2: Old enough to vote?

def check_voting_eligibility():
try:
age = int(input('Please enter your age: '))
if age >= 21:
print('You are eligible to vote')
elif age <0:
print('no negative numbers')
else:
print('You are not eligible to vote')

except Exception as e:
print('error',e)

check_voting_eligibility()


# Exercise 3: Calculate Dog Years
def calculate_dog_years():
age = int(input('input a dogs age: '))
if age<= 2:
dog_years = age*10
else:
dog_years = (2*10)+((age-2)*7)
print(f'the dogs age in dog years is{ dog_years}')
calculate_dog_years():


# Exercise 4: Weather Advice
def weather_advice():
cold=input('is it cold? (no/yes)').lower()
raining=input('is it raining???(yes/no)').lower()
if cold=='yes'and raining=='yes':
print('Wear a waterproof coat')
elif cold=='yes'and raining=='no':
print('Wear a warm coat')
elif cold=='no'and raining=='yes':
print('Carry an umbrella')
else:
print('Wear light clothing')


weather_advice()

# Exercise 5: Fizz Buzz
def fizz_buzz():
for i in range(1,51):
if i%3==0:
print('fizz')
elif i%5==0:
print('buzz')
elif:
    print(i)
fizz_buzz()