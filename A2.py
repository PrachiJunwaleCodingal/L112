# Program to check if the Nth bit is set or not 
    # step1-Make a mask variable by left shifting 1 by (n-1) times 
    #ex- If you want to check the 3rd bit, you shift 1 two times:  0001 becomes 0100. which is masked number
    
    #step2- example
    #Number: 1101 (The 3rd bit is 1)
    #Mask:   0100 (Our mask from above)
    #-----------------
    #Result: 0100 (Non-zero! This means "True" in Python)

def setOrNot(number, n):

    if number & (1 << (n - 1)):
        print( "\nSET")
    else:
        print("\nNOT SET")
 
 
number = int(input("Enter number : "))
n = int(input("Enter bit number : "))
setOrNot(number, n)





