while True:
    answer = input("what would you like to do (q to end program): ")
    if answer == "add":
        add()
    elif answer == "delete":
        delete()
    elif answer == "edit":
        edit()
    elif answer == "q" or answer == "Q":
        break
    else:
        print("please enter add, delete, edit query or q to end the program ")