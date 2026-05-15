# edited by menaabahaa for GitHub assignment
n = 11

is_prime = True

for i in range(2, n):
    if n % i == 0:
        is_prime = False

print(is_prime)
