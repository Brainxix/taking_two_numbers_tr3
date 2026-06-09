#ask for two numbers and find the difference between them
A = int(input("enter a number: "))
B = int(input("enter another number: "))



#find the difference between the two numbers and print the answer
if A > B:
    ans = A - B

    print(f'the answer is {ans} where {A}-{B} = {ans}')

elif A < B:
    ans = B - A

    print(f'the answer is {ans} where {B}-{A} = {ans}')

else:
    print("both numbers are equal")