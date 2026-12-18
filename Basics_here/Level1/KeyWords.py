# Keywords are reserved words in Python that have predefined meanings and specific purposes.
# We cannot use keywords as variable names, function names or identifiers.

import keyword
print(keyword.kwlist)

#to check we can use 
print(keyword.iskeyword("if"))
print(keyword.iskeyword("name"))
print(keyword.iskeyword("class"))

# Keyword	        Purpose
# if	            Conditional statement
# else	            Alternative condition
# elif	            Additional condition
# for	            Loop
# while	            Loop
# break	            Exit a loop
# continue	        Skip current iteration
# pass	            Empty placeholder
# def	            Define a function
# return	        Return a value
# class	            Define a class
# import	        Import a module
# from	            Import specific items
# as	            Create an alias
# try	            Exception handling
# except	        Handle exceptions
# finally	        Execute cleanup code
# raise	            Raise an exception
# True	            Boolean true
# False	            Boolean false
# None	            Represents no value
# and	            Logical AND
# or	            Logical OR
# not	            Logical NOT
# in	            Membership check
# is	            Identity check
# lambda	        Anonymous function
# global	        Declare global variable
# nonlocal	        Refer to enclosing scope
# assert	        Debugging assertion
# del	            Delete a reference
# async	            Define asynchronous code
# await	            Await asynchronous operation
# yield	            Produce generator values