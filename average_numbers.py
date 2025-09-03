#A program that will keep asking for numbers until you tell it not to
#The program keeps a running total and counts the numbers each time the loop runs

total = 0
number_of_numbers = 0
while True:
    s = input("Type a number to add to the list, or type nothing to stop adding numbers:")
    if s.isnumeric():
        total += int(s)
        number_of_numbers += 1
        print("The number " + s + " has been added to the list")
    if s == "":
        break
avg = total/number_of_numbers
print(avg)
