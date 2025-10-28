#saved as input_mod.py
def get_data():
    a = int(input("Enter no 1: "))
    b = int(input("Enter no 2: "))
    c = int(input("Enter no 3: "))
    return(a,b,c)
#validate_mod.py
def validate_data(a,b,c):
    if 100<=a<=999 and 100<=b<=999 and 100<=c<=999:
        return True
    else:
        print("Invalid Input - Quitting...")

#saved as max_mod.py
def find_max(a,b,c):
    return max(a,b,c)

#display_mod.py
def display_maximum(max):
    print("Maximum no: ",max)

main()
    
    
