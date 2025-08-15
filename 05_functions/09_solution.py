def even_nums(num):
    for i in range(2,num+1, 2):
        yield i
        
            
# print(even_nums(20))
for i in even_nums(20):
    print(i, end=" ")