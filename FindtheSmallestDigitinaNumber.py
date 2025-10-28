n = int(input())
mindig = 9
while n > 0:
    dig = n%10
    if dig < mindig:
        mindig = dig
    n //= 10

print(mindig)
