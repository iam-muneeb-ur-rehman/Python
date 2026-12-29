"""FizzBuzz from 1 to 30."""

for n in range(1, 31):
    word = "Fizz" * (n % 3 == 0) + "Buzz" * (n % 5 == 0)
    print(word or n, end=" ")
print()
