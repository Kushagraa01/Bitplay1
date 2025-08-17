def number_of_zeros_and_ones(n):
      ones=0
      zeros=0
      
      while(n):
        if(n&1==1):
                ones+= 1
        else:
                zeros+= 1
        n >>= 1 
            
      print(f"Zeros in the given number: {zeros}, and ones in the given number: {ones}")


num1=int(input("Enter the value: "))
number_of_zeros_and_ones(num1)
