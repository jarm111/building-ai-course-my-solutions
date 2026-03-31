import random

def main():
    rand_val = random.random()
    favourite = "dogs"
    if rand_val < 0.1:
        favourite = "cats"
    elif rand_val < 0.2:
        favourite = "bats"
    print("I love " + favourite) 

main()

# Example solution

#    import random

#    x = random.random()
#    if x < 0.8:
#       favourite = "dogs"
#    elif x < 0.9:
#       favourite = "cats"
#    else:
#       favourite = "bats"
      
#    print("I love " + favourite)
