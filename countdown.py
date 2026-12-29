import time
import sys
import math
from functools import lru_cache

class CountdownChallenge:

    def __init__(self):
        self.call_counter = 0
        self.max_safe_limit = 900

    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    PURPLE = "\033[95m"
    RESET = "\033[0m"
    BOLD = "\033[1m"

    def countdown(self, number, delay=1, depth=0):
        self.call_counter += 1

        if number < 0:
            raise ValueError("Countdown cannot be negative.")

        if number > self.max_safe_limit:
            raise RecursionError(f"Number exceeds safe recursion limit ({self.max_safe_limit}).")

        indent = "  " * depth

        if number == 0:
            print(f"{indent}{self.GREEN}{self.BOLD}🚀 TIME'S UP! (Total recursive calls: {self.call_counter}){self.RESET}")
            return

        color = self.RED if number <= 3 else (self.YELLOW if number <= 5 else self.CYAN)
        print(f"{indent}{color}Countdown: {number} [Depth: {depth}]{self.RESET}")

        time.sleep(delay)
        self.countdown(number - 1, delay=delay, depth=depth + 1)
        print(f"{indent}{self.PURPLE}↩ Unwinding stack frame: {number}{self.RESET}")

    def recursive_factorial(self, n):
        self.call_counter += 1
        if n < 0:
            raise ValueError("Factorial is not defined for negative numbers.")
        if n <= 1:
            return 1
        return n * self.recursive_factorial(n - 1)

    @lru_cache(maxsize=None)
    def fast_fibonacci(self, n):
        self.call_counter += 1
        if n < 0:
            raise ValueError("Fibonacci is not defined for negative numbers.")
        if n <= 1:
            return n
        return self.fast_fibonacci(n - 1) + self.fast_fibonacci(n - 2)

    def run(self):
        while True:
            print(f"\n{self.BOLD}{self.BLUE}{'=' * 45}")
            print("⏱️  ADVANCED RECURSION COUNTDOWN CHALLENGE")
            print(f"{'=' * 45}{self.RESET}")
            print("1. Run Recursive Countdown")
            print("2. Calculate Recursive Factorial")
            print("3. Calculate Memoized Fibonacci (lru_cache)")
            print("4. Exit")

            choice = input("\nSelect an option (1-4): ").strip()
            self.call_counter = 0

            try:
                if choice == "1":
                    num = int(input("Enter starting number (e.g., 5): "))
                    delay = float(input("Enter delay in seconds (e.g., 0.5): "))
                    print()
                    self.countdown(num, delay=delay)

                elif choice == "2":
                    num = int(input("Enter a non-negative integer: "))
                    result = self.recursive_factorial(num)
                    print(f"{self.GREEN}✅ {num}! = {result} (Calls: {self.call_counter}){self.RESET}")

                elif choice == "3":
                    num = int(input("Enter Fibonacci position (e.g., 35): "))
                    self.fast_fibonacci.cache_clear()
                    result = self.fast_fibonacci(num)
                    print(f"{self.GREEN}✅ Fibonacci({num}) = {result} (Cached Calls: {self.call_counter}){self.RESET}")

                elif choice == "4":
                    print(f"{self.CYAN}Goodbye!{self.RESET}")
                    break

                else:
                    print(f"{self.RED}Invalid option. Choose 1–4.{self.RESET}")

            except ValueError as e:
                print(f"{self.RED}❌ Input Error: {e}{self.RESET}")
            except RecursionError as e:
                print(f"{self.RED}❌ Recursion Limit Error: {e}{self.RESET}")

if __name__ == "__main__":
    app = CountdownChallenge()
    app.run()
