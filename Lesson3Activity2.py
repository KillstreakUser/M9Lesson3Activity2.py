n = int(input("Enter a number for value n: "))
guess = input("How many times does a countdown call itself for n = " + str(n) + "?")

input("Recursion -- watch each call. Press <Enter> to Run")
def countdown(num):
    print(" call - n = ", num)
    if num > 0:
        countdown(num - 1)
countdown(n)
print(" Calls =", n+1, " your guess: ", guess, " -> O(n)")

input("Watch calls grow with N. Press <Enter> to Run")
for size in [5, 10, 100, 1000]:
    print(" n =", size, " calls = ", size + 1, " -> O(n)")