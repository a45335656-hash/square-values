def filter_squares(start, end, choice):
    for num in range(start, end + 1):
        square = num * num
        
        if choice == "even" and square % 2 == 0:
            print(square)
        elif choice == "odd" and square % 2 != 0:
            print(square)
filter_squares(1, 10, "even")