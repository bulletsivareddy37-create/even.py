a = int(input())
if (a > 0):
    for i in range(1, a + 1):
        for j in range(1, a + 1):
            if (a % 2 == 1):
                if (j % 2 == 0):
                    print("0", end=" ")
                else:
                    print("1", end=" ")
            else:
                if ((i+j) % 2 == 0):
                    print("1", end=" ")
                else:
                    print("0", end=" ")
        print()
else:
    print("Invalid Input")