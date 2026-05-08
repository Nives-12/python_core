#while

i=1
while i<=5:
    print(i,end=" ")
    i=i+1

# 1 2 3 4 5
# i i  i i i

for i in range(1,50):
    if i%2==0:
        print(i,end=" ")
# # count digit
# #876544567 = 10

n=int(input("enter the number"))
count =0
while n>0:#56789
   # 98765 = 0
    n=n//10 #___X____
    count = count+1 # 0 ->1->2->3>4

print("number of digits",count)

