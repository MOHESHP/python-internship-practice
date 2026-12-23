marks=int(input("Enter marks:"))
if marks < 0 or marks > 100:
    print("Invalid marks entered,")
elif marks>=90 and marks<=100:
    print("GRADE A")
elif marks>=75 and marks<=89:
    print("GRADE B")
elif marks>=50 and marks<=74:
    print("GRADE C")
else:
    print("FAIL")
