rnum = int(input("Enter a random number: "))
while True:
    ui = int(input("Enter user input: "))
    if ui==rnum:
        print("correct")
        break
    elif ui<rnum:
        print("Too Low")
    else:
        print("Too High")