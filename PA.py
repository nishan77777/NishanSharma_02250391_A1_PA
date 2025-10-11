#For Perfect Number Sum Calculator
def perfect_number_sum_calculator():
    while True:
        try:
            x = int(input("Enter staring range value: "))
            y = int(input("Enter ending range value: "))

            sum_of_perfect_numbers = 0

            for n in range(x, y + 1):
                tdivisor = 0
                for i in range(1, n):
                    if n % i == 0:
                        tdivisor += i
                if tdivisor == n:
                    sum_of_perfect_numbers += n
            print (f"The sum of the perfect numbers in the given range is {sum_of_perfect_numbers}\n")
            break
        except ValueError:
            print("Invalid input. Please enter integer values only.\n")
            
perfect_number_sum_calculator()
