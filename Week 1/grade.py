# + - * / are all Arithmetic Operators
# > < >= <= == are all Comparison Operators
# == equality operator and it returns True if both values are the same and False otherwise
# >= gte operator and it returns True if the value on the left is gt or equal to the value on the right

# input() always returns a string
# we need to type-cast our string to a number value for the comparison operator >= to work
# for now just think of float() as a function that converts your string to an decimal (actually a type-cast)
grade = float(input("What's your grade or Guess the secret number? ")) 

secretNum = 67

if secret == 67:
    print("Ahhhhhh 676767676767676")

elif grade >= 100: # exit condition - when do you stop your program?
    print("Beast mode.")
elif grade >= 90: # only runs if the previous condition is False
    print("A game.")
elif grade >= 80: # only runs if the previous condition is False
    print("Beta Ohio")
elif grade >= 70: # only runs if the previous condition is False
    print("Okey dokey")
elif grade < 70: # only runs if the previous condition is False
    print("Keep trying")