test_dictionary={"codingal":2,"is":2,"best":2,"for":2,"coding":2}
print("The original dictionary:"+str(test_dictionary))
k = 2
res = 0
for key in test_dictionary:
    if test_dictionary[key] == k:
        res = res+1
print("The frequency of k is:",str(res))