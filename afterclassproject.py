def rightmost_set_bit(n):
    count=1
    while(n):
     if(n&1==1):
        break
     else:
        count+=1
        n>>=1
    return count


n1=int(input("Please enter your value: "))
print(f"The position of right most set bit of {n1} is {rightmost_set_bit(n1)}")
