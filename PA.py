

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
            


#For wiight Unit Converter
def weightconverter():
    while True:
        try:
            w= int(input("Enter value: "))
            while True:
                ask = input("To convert from Kg to pounds type 'K' and for pounds to Kg type 'P': ").upper()
                if ask == 'K':
                    print(f"{w} Kg is equal to {w * 2.20462} pounds\n")
                    break
                elif ask == 'P':
                    print(f"{w} pounds is equal to {w / 2.20462} Kg\n")
                    break
                else:
                    print("Invalid input. Please enter 'K' or 'P'.\n")
            break
        except ValueError:
            print("Invalid input. Please enter numeric values only.\n")


# Vowel Counter
def vowel_counter():
    vowels = ["a", "e", "i", "o", "u"]
    count = 0
    while True:
        text = input("Enter text: ").lower()
        for v in vowels:
            count += text.count(v)
        print(f"The number of vowels in the given text is {count}\n")
        break


# For finding Average and Range
def average_and_range():
   num = []
   while True:
       try:
           user = int(input(" Enter for how many numbers you want to find average and range: "))
           for i in range(user):
               value= int(input(f"Enter number {i+1}: "))
               num.append(value)
           avg = sum(num) / len(num)
           ran = max(num) - min(num)
           print(f"The average is {avg} and the range is {ran}\n")
           break
       except ValueError:
           print("Invalid input. Please enter numeric values only.\n")


# For Reversingstring with word count
def reversing_string_with_word_count():
    text = input("Enter word you want to  reverse: ")
    words = text.split()
    wcount = len(words)
    reversed_woed = text[::-1]
    print(f"Your word has {wcount} words and reasd {reversed_woed} when reversed\n")


#For Specific Word Counter 
def specific_word_counter():
    """
    Counts specific words ('is', 'are', 'has', 'have') from the provided text file URL.
    Returns:
        dict: Counts of each specific word
    """
    url = "https://gist.githubusercontent.com/konrados/a1289ade329ac6f4598ebf5ee3dbcb3c/raw/"
    try:
        response = urllib.request.urlopen(url)
        text = response.read().decode('utf-8').lower()
        target_words = ["is", "are", "has", "have"]
        counts = {word: text.split().count(word) for word in target_words}
        return counts
    except Exception as e:
        return {"error": str(e)}

#main Interface 
def main():
    while True:
        print("\nSelect a Function (1-6)")
        print("1. Perfact Number Sun Calculator")
        print("2. Wight Unit Converter")
        print("3. Vowel Counter")
        print("4. Average and Range Finder")
        print("5. String Reverse with word count")
        print("6. Sepecific Word Counter")
        print("0. Exit")
        choice = int(input("Enter Your choice: "))
        if choice == 1:
            perfect_number_sum_calculator()
        elif choice ==2:
            weightconverter()
        elif choice ==3:
            vowel_counter()
        elif choice ==4:
            average_and_range()
        elif choice ==5:
            reversing_string_with_word_count()
        elif choice ==6:
            result = specific_word_counter()
            print(result)
        elif choice == 0:
            print("You have entered 0, Therefore thr program has ended. THE END")
            break
        else:
            print( "You have entered Invalid Option\n")
main()

    
    

        
        

        


        


