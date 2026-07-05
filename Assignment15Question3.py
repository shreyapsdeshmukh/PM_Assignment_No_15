CheckOdd = lambda No : (No % 2 == 1)

def main():
    Data = [13,12,8,10,11,20]

    print("Input data is : ",Data)

    FData = list(filter(CheckOdd,Data))

    print("Even number after filter is : ",FData)
    
if __name__ == "__main__":
    main()