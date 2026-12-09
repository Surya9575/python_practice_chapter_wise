# Create a set containing five integers and print it
# sets={1,2,3,4,5}
# print(sets,type(sets))


# Create a set containing duplicate values. Observe how Python handles duplicates
# sets={1,2,3,8,4,2,3,6,3,1,}
# print(sets)           # output will be={1.2.3.4.6.8} in sorted way



# Create an empty set and check its data type. 
# sets={}
# print(type(sets))      #type:-class 'dict'
# sets=set()
# print(type(sets))      # <class 'set'> type converstion 



# # Add one new element to an existing set using add()
# sets={1,2,3,46,3,3,6}        #first remove all dublicates and arrange in asanding oder
# sets.add(33)
# print(sets)



# Add multiple elements to a set using update()
# sets={1,22,3,4,7,5,3,9}
# sets.update([22,3,3,44,55,66,7,])
# print(sets)



# Remove an element from a set using remove()
# sets={2,44,2,1,8,7,6,5,4,4}
# sets.remove(2)
# print(sets)



# Remove an element using discard(). What happens if the element does not exist?
# sets={1,3,4,5,3,2,48,6,5}
# sets.discard(2)
# sets.discard(45)              # missing element but does not come error 
# print(sets)



# Remove an arbitrary element using pop()
# sets={1,2,3,4,5,6,7,8,9}
# x1=sets.pop()
# x2=sets.pop()
# x3=sets.pop(7)           # pop takes zero argument <typeError>
# print(x1,x2,x3)
# print(sets)



# Delete all elements from a set using clear()
# sets={1,2,3,4,5,6,7,7,8,}
# sets.clear()
# print(sets)                 # output will := set()



# Check whether a particular element exists in a set using the in operator
# sets={1,2,3,4,5,5,6,7,7,8}
# print(2 in sets)            #true
# print(22 in sets)            #false
# print(24 in sets)
# print(7 in sets)




