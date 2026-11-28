                                    #--------------Modules, Pip and Comments-------------

#modules: flask, django. Module is a file containing code written by somebody else in general, which can be imported and used in program.
#pip is the package manager in python, used to install module on system.
#REPL - Read evaluate print loop.


                                        #-------Variable and Datatype-------
#Variable is a name given to memory space as a container. int, float, strings, boolean, none(to mark nothing resides inside that variable)

                                         #---operators in python---

#Airthmetic operator: + - * /
#Assignment Operator: =, +=, -= etc.
#Comparision operator: ==, >, <=, != etc, Comparisin operators always return Boolean values, either True or False.
#Logical Operator: and, or, not.


# in '7+4=11', 7 & 4 are operands + is operator and 11 is result.
# b += 3; says increase the value of b by 3 and then assign it to b.
# not operator just changes the value from True/False to False/True. 
#type and typecast helps cognizing and changing the type of data.
#Input fuction asks for value from user itself.






                                        #----------Strings---------------
#Slicing strings and Negative Slicing. (variable_name[0:])
#[1:9:4], Indexing.
#length, endswith & startswith, replace, find functions.
#Strings are immutable.

#Escape sequence Characters: \n, \t, \"\", \\; etc.



                                        #---------Lists and Tuples.------------
#Python lists [] are containers to store values of any datatypes.
#Lists are mutable, and indexing is applicable like that on strings.
#List methods: Append, Sort, Reverse, Insert(Index, Value), Pop, Remove. (List_name.function.)

#Tuple () is an immutable datatype to store values.
#Tuple methods: Index, Count.
#Select > F2(Change all occurence).


                                        #-------------Dictionary and Sets.---------------------
#Dictionary {} is list of key value pairs, unordered, mutable, indexed, cannot contain duplicate keys. Indexing applicable tothat of keys of values.
#Functions: Items, Keys, Values, Update, Get, Pop. (dict_variable_name.function)

#Sets {} is the collection of non repititive objects, unordered, unindexed, immutable.
#---Empty Set forms like - empty_set = set().---
#Set Methods: Add, Unioin, Intersection, Length, Remove, Pop, Clear, etc.



                                        #---------Conditional Expression------------------
#To be able to execute instructions when certain condition is met.
#if,elif,else ladder. Importance of ":", "break" & "Indentation".
#Elif statements can come multiple times. Two If statements run independently.






                                        #----------LOops in Python--------------
#While loop: the condition is checked first, if true the body of the loop is executed, otherwise not. Condition Checked = Execution.
#While loop Conditional statement must result FALSe at some state to prevent an infinite loop.
#For loop: is used to iterate through a sequence like list, tuple, or strings; that are iterable.
#For Loop with Else: An optional else can be used if a code is to be executed when a loops exhausts. Like: else:
                                                                                                                #print("done") / break etc.
#Range function: Used to generate a sequence of numbers. Range function can be specified the start, stop and step_size --> range(start, stop, step_size).

#Break & Continue: Break = exit the loop just as the condition is met in the given loop; Continue = Skip the given value/condition in the loop and continue to the next till the last value of the loop exisits 
#Pass: Null statement is a null statement in python. It instructs to do nothing and chill, passing the ball to next lines of code.





                                        #------------------Functions and Recursions-----------
#Function: A group of statement performing specific task for multiple times, when called. There are Builtin functions and User defined function.
#Parameter: In the parentheses of Function at the time of defining it. def greet(name)....
#Argument: Actual value passed to function at time of call. ...(MANU)...
#return: We say - function tu ye value leke ja, jo bhi variable mange, usko dedena. (lol) return, return "done", return 7 etc.
#Default Parameter: def greet(name, ending="Thank You"). in such case arguments don't necessarily needed to be passed at the time of call.

#Recursion: Recursion is a function that calls itself. Used to directly use a mathematical formula as function.
#Factorial(n) = n * Factorial(n-1).
# Put "Return" in the end syntax for avoiding the infinite loop.

  



                                        #(-----------------Snake, Water, and Gun Game.-------------------------------)

                                                    #---------FILE I/O---------------:
 #The random-access-memory[RAM] is volatile, and all its contents are lost once a program terminates, in order to persist(save in a sense) the Data [audio, video, text etc] forever, we use files.
#A file is data stored in a storage device. A Python program can talk to the file by reading/writing content in it  .
#Types of Files: Text Files & Binary Files.
#Functions: Open, Read "r"(by default), Write"w", Close, Readline(), Type(lines),  Append"a", Update "+", rb/rt - read in binary/text mode.
#With statement like :- with open("file.txt") as f:
                            # print(f.read()) omits the explicit use of "close" file function at end.
 





                                        #---------------Object Oriented Programming------------------
#This concept focuses on using reusable code. 
#A Class is a blueprint for creating object. When a class is defined a template is defined, memory is allocated only after object instantiation. It defines properties and behaviors, but doesn't exists physically.
#An Object is an instantiation of a class, the actual tangible result created from the blueprint 'Class'.
#Attributes of Class is assigned to all the objects under its parameters, but Attributes assigned to Objects remain specific to them only called Instance Attribute, and they are on preference over the Class Attributes.
#Self refers to the instance of the class, automatically passed with a function call from an object. A default argument in a function.
# @Staticmethod, a Decorator, before calling a function shows we don't want self parameters from where the function belongs to.
#__init__() method, a constructor, is special method which is ran for first as soon as the object is created. It takes self argument and can also take further arguments.







                                        #----------------Advanced Python---------------------
#Walrus
#EXception
#Raising Exceptions (Try)
#Try and Else
#Try & Finally
#Match case
#Finally: Finally overwrites the 'return' under functions.
#__name__: A hidden variable Python Automatically creates for every file. It stores the name of the file currently being processed.
#__main__: A specific text label Python assigns to the "__name__" variable of whichever file you choose to execute directly.
    #
#Local Variable & Global Variable. #Global and Local Keywords to alter the Value of the variables to be printed.
#Enumerate
#List Comprehension: 
                # ListX = [i*i for i in ListY] 





                                        #---------------Advanced Python 2-----------------------
#VirtualEnvironment (".venv") : for seprating variety of packages and modules from each other to save overall Global Environment Conflicts.
            #Steps to doable things with V.Environment: 
                                #1. Terminal command to install the package - "virtualenv env"
                                #2. We create new Environment using - "virtualenv myprojectenv" (Next step is to activate it.)
                                #3. ACtivation - ".\env\Scripts\activate.ps1"
                                #4. Pip Freeze to get all the packages installed in a given python environment along with the versions - "pip freeze > requirements.txt"
                                #5. Same requirement.txt, the package info file can be use to replicate a new virtual environment with same exact available packages like the previous one with - "pip install -r requirements.txt"
                                #6. deactivation command - "deactivate".

#Lambda Functions: With the keyword "Lambda", it lets you use a variable instead function itself. SyntaxLike - "lambda argument:expressions"
                                                                                        # such as:-
                                                                                                # square = lambda x:x*x
                                                                                       
                            
#Lambda Functions: With the keyword "lambda", it lets you use a variable instead function itself. SyntaxLike - "lambda argument:expressions"
                                    # such as:-
                                            # square = lambda x:x*x
#Join Method: In Iterable Objects it creates a String.
#Format Method (Strings): Formats the values inside the strings into a desired output - "stringXYZ.format(p1,p2....)". (the f" string has replaced the method maybe.) 
#Map: Map applies a fuction to all the items in a input_list.
#Filter: Creates a list of items for which the function returns true.
#Reduce applies a rolling computation to sequential pair of elements. "Sequential Computation".
























                                                                                       
                            

#-------------------------------WEBSITES--------------------------
#1. Stackoverflow