numbers = [10,20,30,40,20,50]

print("Sum:",sum(numbers))
print("Maximum:",max(numbers))
print("Minmum:",min(numbers))

unique_numbers = list(set(numbers))
print("Unique List:",sorted(unique_numbers))

sorted_number = sorted(set(numbers))
print("Second Largest:",sorted_number[-2])

list1 = [1,2,3]
list2 = [4,5,6]

merged_list = list1 + list2
print("Merged List:", merged_list)

my_list = [1,2,3,4,5]

rotated_list = my_list[2:] + my_list[:2]
print("Rotated List:",rotated_list)