numbergreater =int(input("Enter the number of greater:")) 
numbersmaller = int(input("Enter the number of smaller:"))

while numbersmaller:
    numberstore = numbersmaller
    numbersmaller = numbergreater%numbersmaller
    numbergreater = numberstore

    print("The GCD is:", numbergreater)