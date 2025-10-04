# print 1 to 100 horizontally and reverse
for i in range(100, 0, -1):
    # if number is prime not print
    if i > 1:
        for j in range(2, int(i**0.5) + 1):
            if i % j == 0:
                break
        else:
            continue

    if i % 15 == 0:  # Divisible by both 3 and 5
        print('FooBar', end=' ')
    elif i % 3 == 0:
        print('Foo', end=' ')
    elif i % 5 == 0:
        print('Bar', end=' ')
    else:
        print(i, end=' ')
print()  # for newline after the loop