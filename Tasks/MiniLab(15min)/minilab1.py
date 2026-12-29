#one variable , print highest word in string

# a= "Manooj Kumar is going to office"

a="He is going to office afternoon"

newstring=a.split() #split the sentence

highest= " " #empty string to store new value

for i in newstring: #for loop
    if len(i) > len(highest): #logic for selecting highest
        highest = i

print("highest word",highest)
print("number of chara",len(highest))

#logic for mulitple value
#string
#declare empty string to store value
#use max() funtion to check the loop
#use result var to store the result
#then print