
#1.
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        print('*',end='')
    print()    


#2
n=int(input())
for row in range (1,n+1):
    for col in range(1,n+1):
        if col%2==1:
            print('*',end='')
        else:
            print('@',end='')
    print()        


#3
n=int(input())
for row in range (1,n+1):
    for col in range(1,n+1):
        if row%2==1:
            if col%2==1:
                print('*',end='')
            else:
                print('@',end='')

        else:
            if col%2==1:
                print('@',end='')
            else:
                print('*',end='')
    print()


#4
n=int(input())
for row in range (1,n+1):
    for col in range(1,n+1):
        if row==col:
             print('*',end='')
        else:
            print('@',end='')
    print()

#5
n=int(input())
for row in range (1,n+1):
    for col in range(1,n+1):
        if row+col==n+1:
            print('*',end='')
        else:
            print('@',end='')
    print()


#6
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if row==col or row+col==n+1:
            print('*',end='')
        else:
            print('@',end='')
    print()

#7
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if row==col:
            print('*',end='')
        else:
            print(' ',end='')
    print()


#8
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if row>=col:
            print('*',end='')
        else:
            print(' ',end='')
    print()
#OR ......#OR.....

#9
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if row<=col:
            print('*',end='')
        else:
            print(' ',end='')
    print()

#10
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if row+col>=n+1:
            print('*',end='')
        else:
            print(' ',end='')
    print()

#11
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if row+col<=n+1:
            print('*',end='')
        else:
            print(' ',end='')
    print()

'''
#GENERIC APPROACH(Que No: 8,9,10,11)
Step-1:
    How many inner loop  we need
Step-2:
    1-stars
    2-spaces
step-3:
    check whether they are dependent or independent on rows
    change = dependent
    constant = independent  

#12
n=int(input())
stars=1
for row in range(1,n+1):
    for st in range(1,stars+1):
        print('*',end='')
    print()
    stars+=1

#13
n=int(input())
stars=n
for row in range (1,n+1):
    for st in range(1,stars+1):
        print('*',end='')
    print()
    stars-=1

#14
n=int(input())
spaces=n-1
stars=1
for row in range(1,n+1):
    for sp in range(1,spaces+1):
        print(' ',end='')
    for st in range(1,stars+1):
        print('*',end='')
    print()
    spaces-=1
    stars+=1


#15
n=int(input())
stars=n
spaces=0
for row in range(1,n+1):
    for sp in range(1,spaces+1):
        print(' ',end='')
    for st in range(1,stars+1):
         print('*',end='')    
    print()
    stars-=1
    spaces+=1


#16
n=int(input())
spaces=0
stars=1
for row in range(1,n+1):
    for sp in range(1,spaces+1):
        print(' ',end='')
    for st in range(1,stars+1):
         print('*',end='')
    print()
    spaces+=1
 

#17
n=int(input())
spaces=n-1
stars=1
for row in range(1,n+1):
    for sp in range(1,spaces+1):
        print(' ',end='')
    for st in range(1,stars+1):
         print('*',end='')
    print()
    spaces-=1
    

#18
n=int(input())
spaces=n-1
stars=1
for row in range(1,n+1):
    for sp in range(1,spaces+1):
        print(' ',end='')
    for st in range(1,stars+1):
         print('*',end='')
    print()
    spaces-=1
    stars+=2


#19
n=int(input())
spaces=n//2
stars=1
for row in range(1,n+1):
    for sp in range(1,spaces+1):
        print(' ',end='')
    for st in range(1,stars+1):
         print('*',end='')
    print()
    if row<=n//2:
        spaces-=1
        stars+=2
    else:
        spaces+=1
        stars-=2

#20
n=int(input())
spaces=0
stars=(n*2)-1
for row in range(1,n+1):
    for sp in range(1,spaces+1):
        print(' ',end='')
    for st in range(1,stars+1):
         print('*',end='')
    print()
    spaces+=1
    stars-=2

    
#21
n=int(input())
spaces=n//2
stars=1
for row in range(1,n+1):
    for sp in range(1,spaces+1):
        print(' ',end='')
    for st in range(1,stars+1):
        if st==1 or st==stars:
            print('*',end='')
        else:
            print(' ',end='')
    print()
    if row<=n//2:
        spaces-=1
        stars+=2
    else:
        spaces+=1
        stars-=2


#22...........
n=int(input())
spaces=0
stars=n//2
for row in range(1,n+1):
    for sp in range(1,spaces+1):
         print(' ',end='')
    for st in range(1,stars+1):
        print('*',end='')
    print()
    if row<=n//2:
        stars+=2
....................
'''



















    
        














