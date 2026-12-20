name = ["Aaditya", "mimo", "Leo", "Anish"]
print (name[0])
print (name[-4])
print (name[2])
print (name[-2])
print (name[1])
print (name[-3])

name = ["Aaditya"]
name = name*4
print(name)

number = [1, 2, 3, 4,] * 2
print(number)

def match_words(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            lst.append(word)
            print("List of word with first and last chracter same \n", lst)
            return ctr
    return ctr

count = match_words(["abc", "cfc", "xyz", "aba", "1221"])
print("number of words having first and last chracter same: ", count)


L = [4, 5 ,1, 2, 9, 7, 10, 8]
print("Original list: ", L)

count = 0

for i in L:
    count+= 1

    avg = count / len(L)

    print("sum = ", count)
    print("average = ", avg)

    L.sort()
    print("smallest element is: ", L[0])
    print("Largest element is: ", L[-1])