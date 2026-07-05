Square = lambda No : (No * No)

def main():
    Data = [13,12,8,10,11,20]

    print("Input data is : ",Data)

    MData = list(map(Square, Data))

    print("List of square is : ",MData)
    
if __name__ == "__main__":
    main()