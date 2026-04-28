import math

x = int(input("Enter number: "))
c = int(input("Enter number: "))
a_value = 1
total_sum = 0

for n in range(0, 3):
    term = a_value * (x - c)**n
    total_sum = total_sum + term

    print(f"When nis {n}, the term is: {term}")

    print(f"The final total sum is: {total_sum}")
