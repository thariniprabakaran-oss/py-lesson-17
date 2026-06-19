def mW(words):
    ctr=0
    lst=[]
    for word in words:
        if len (word)>1 and word[0]==word[-1]:
            ctr+=1
            lst.append(word)

    print("List of words with first and last same letter\n",lst)
    return ctr
count=mW(['abc','cfc','xyz','aba','1221'])
print("No of words with first and last same letter: ", count)