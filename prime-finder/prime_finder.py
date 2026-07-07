"""
Answers two questions about primes: "is this one number prime?" (trial
division up to the square root) and "give me every prime below N" (the classic
Sieve of Eratosthenes, which crosses out multiples instead of testing each).
"""
import math


def is_prime(n):
    """Return True if n is a prime number."""
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    for i in range(5, int(math.isqrt(n)) + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True


def primes_up_to(limit):
    """Return all primes <= limit using the Sieve of Eratosthenes. O(n log log n)."""
    if limit < 2:
        return []
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i:: i] = [False] * len(sieve[i * i:: i])
    return [i for i, prime in enumerate(sieve) if prime]


if __name__ == "__main__":
    n = int(input("Check a number for primality: "))
    print(f"{n} is {'prime ✅' if is_prime(n) else 'not prime ❌'}")

    limit = int(input("List all primes up to: "))
    primes = primes_up_to(limit)
    print(f"Found {len(primes)} primes:")
    print(primes)
