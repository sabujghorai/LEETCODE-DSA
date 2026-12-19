str = "asdfsdsa"
for i in range(len(str)):
    for j in range(i+1,len(str)):
        if str[i] != str[j]:
            print(str[i]+str[j])
        else:
            print(None)