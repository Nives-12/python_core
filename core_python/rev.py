5678
8765
N=int(input())
rev=0 

while N!=0:
    rev = rev*10+N%10
    N= N//10
print(rev)
#   0   = 0+ 5678%10
#   8765   = 0*10+ 0%10

# 567  = 5678//10







