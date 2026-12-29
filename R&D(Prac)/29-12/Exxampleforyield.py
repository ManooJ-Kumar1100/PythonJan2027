def car_bookings():
    bookings = [
        "Hyundai Verna",
        "BMW",
        "Audi",
        "Honda"
    ]
    for booking in bookings: #iterable concept
        yield booking

for car in car_bookings(): #iterator concept
    print("Booking:", car)

#we are using iterable and iterator concept...

# function for yield..
# Function	Purpose
# iter()    Gets an iterator from an iterable
# next()  	Gets the next generated value
# list()  	Collects all generator values into a list
# tuple() 	Collects values into a tuple
# sum()	    Calculates the sum of generated numbers
# max()	    Finds the highest generated value
# min()	    Finds the lowest generated value