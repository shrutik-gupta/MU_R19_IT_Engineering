def sum_of_divisors(n):
    total_sum = 0
    for i in range(1, n + 1):
        if n % i == 0:  
            total_sum += i
    return total_sum

# Example usage
n = int(input())
print(sum_of_divisors(n))