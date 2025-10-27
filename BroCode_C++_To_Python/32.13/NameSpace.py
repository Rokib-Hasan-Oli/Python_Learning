# The C++ code uses namespaces to organize code and avoid naming conflicts, allowing you
# to have multiple variables with the same name (x) in different scopes.
# Python doesn't have a direct equivalent to C++'s namespaces. Instead
# we can use modules and classes to achieve similar functionality.

class first:
    x=1
class second:
    x=2

def main():
    x=0 # local variable
    print(f"Local x: {x}")               # Outputs: 0
    print(f"first.x: {first.x}")         # Outputs: 1
    print(f"second.x: {second.x}")       # Outputs: 2

if __name__ == "__main__":
    main()