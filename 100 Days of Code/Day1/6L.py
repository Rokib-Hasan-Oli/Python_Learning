# Exercise 6: Use string concatenation to combine the strings "hello" and "world" with and without a space in between.
print("hello"+"world")  # without space
print("hello"+" "+"world")  # with space
print("hello","world")  # with space using comma
print("hello","world",sep="")  # without space using comma and sep parameter
print("hello","world",sep="-")  # with hyphen using comma and sep parameter
print("hello","world",sep="***")  # with *** using comma and sep parameter
print("hello","world",sep="\n")  # with new line using comma and sep parameter
print("hello","world",sep="\t")  # with tab using comma and sep parameter
print("hello","world",sep="...")  # with ... using comma and sep parameter
print("hello"+"-"*5+"world")  # with ----- using string multiplication and concatenation
print("hello"+" "*5+"world")  # with 5 spaces using string multiplication and concatenation
print("hello"+"."*5+"world")  # with ..... using string multiplication and concatenation
print("hello"+"*"*5+"world")  # with ***** using string multiplication and concatenation
print("hello"+"#"*5+"world")  # with ##### using string multiplication and concatenation
print("hello"+"@"*5+"world")  # with @@@@@ using string multiplication and concatenation
print("hello"+"$"*5+"world")  # with $$$$$ using string multiplication and concatenation
print("hello"+"%"*5+"world")  # with %%%%% using string multiplication and