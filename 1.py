def perfect_number_sum_calculator():
    while True:
        try:
            x = int(input("Enter starting range value: "))
            y = int(input("Enter ending range value: "))

            if x > y:
                print("Starting value must be less than or equal to ending value.\n")
                continue
            if y < 1:
                print("Range must include positive integers only.\n")
                continue

            sum_of_perfect_numbers = 0

            for n in range(max(1, x), y + 1):
                tdivisor = 1  
                if n > 1:
                    for i in range(2, int(n**0.5) + 1):
                        if n % i == 0:
                            tdivisor += i
                            if i != n // i:
                                tdivisor += n // i

                if n > 1 and tdivisor == n:
                    sum_of_perfect_numbers += n

            print(f"The sum of the perfect numbers in the given range is {sum_of_perfect_numbers}\n")
            break

        except ValueError:
            print("Invalid input. Please enter integer values only.\n")

perfect_number_sum_calculator()
