import os
import subprocess

def clear():
    # Use subprocess.run instead of os.system
    if os.name == 'nt':
        subprocess.run('cls', shell=True)
    else:
        subprocess.run('clear', shell=True)


def main():
    while True:
        print("\nWellcome To PC Build Calculator\n")
        print("1 : Create a file")
        print("2 : Read file")
        print("3 : Update file")
        print("4 : Delete a file")
        print("5: Exit")
        try:
            option = int (input("Enter Your Choice: "))
            if option<=0 or option >5:
                raise Exception("invalid not between 1 to 4")
            elif option == 1:

            elif option == 2:

            elif option == 3:

            elif option == 4:

            elif option ==5:
                break
        except Exception as e:
            print(f"Try Again. Enter Only intger value Between 1 to 4\nException : {e}")
        finally:
            input("\nPress Enter any key to continue...")
        clear()
main()