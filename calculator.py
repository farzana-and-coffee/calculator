import pickle 



#__main__
while True:
    print("✴"*48)
    print("                                 WELCOME TO CALCULATOR")
    print("✴"*48)
    print("✴"*48)
    print("CHOOSE WHICH OPERATION WOULD YOU LIKE TO PERFORM")
    print("1)PERFORM CALCULATION ")
    print("2)SEE YOUR PREVIOUS RECORD ")
    print("0)EXIT THE CALCULATOR")
    print("✴"*48)

    try:
        ch=int(input("ENTER THE CHOICE YOU LIKE : "))
    except:
        print("⚠️"*48)
        print("invalid choices . please enter the above given choices")
        print("⚠️"*48)
        ch=int(input("ENTER THE CHOICE YOU LIKE : "))

    if ch==1:
        print("✴"*48)
        print("ENTER THE OPERATION YOU WANT TO PERFORM ")
        print("1) ADD +")
        print("2) SUBTRACT -")
        print("3) MULTIPLY *")
        print("4) DIVIDE /")
        print("5) REMAINDER %")
        print("6) EXPONENTS **")
        print("✴"*48)
        ch2=input("ENTER YOU CHOICE ")
        with open ("cal.dat", "ab") as fobj:
            if ch2=='1' or ch2=='+':
                a=int(input("enter the first number : "))
                b=int(input ("enter the second number : "))
                add=a+b
                print("the answer is: ",add)
                rec=[a,'+',b,'=',add]
                pickle.dump(rec,fobj)
            elif ch2=='2'or ch2=='-':
                c=int(input("enter the first number : "))
                d=int(input ("enter the second number : "))
                sub=c-d
                print("the answer is: ",sub)
                rec=[c,'-',d,'=',sub]
                pickle.dump(rec,fobj)
            elif ch2=='3'or ch2=='*':
                e=int(input("enter the first number : "))
                f=int(input ("enter the second number : "))
                mult=e*f
                print("the answer is: ",mult)
                rec=[e,'*',f,'=',mult]
                pickle.dump(rec,fobj)
            elif ch2=='4'or ch2=='/':
                g=int(input("enter the first number : "))
                h=int(input ("enter the second number : "))
                div=g/h
                print("the answer is: ",div)
                rec=[g,'/',h,'=',div]
                pickle.dump(rec,fobj)
            elif ch2=='5'or ch2=='%':
                i=int(input("enter the first number : "))
                j=int(input ("enter the second number : "))
                rem=i%j
                print("the answer is: ",rem)
                rec=[i,'%',j,'=',rem]
                pickle.dump(rec,fobj)
            elif ch2=='6'or ch2=='**':
                k=int(input("enter the first number : "))
                l=int(input ("enter the second number : "))
                expo=k**l
                print("the answer is: ",expo)
                rec=[k,'**',l,'=',expo]
                pickle.dump(rec,fobj)
            else:
                print("⚠️"*48)
                print("INVALID CHOICES")
                print("⚠️"*48)
    elif ch==2:
        with open ("cal.dat","rb")as fobj:
            f=0
            try:
                while True:
                    f=1
                    L=pickle.load(fobj)
                    print("✴"*48)
                    print(L[0],L[1],L[2],L[3],L[4])
                    print("✴"*48)
            except:
                pass
            if f==0:
                print("⚠️"*48)
                print("YOU HAVE NOT PERFORMED ANY CALCULATION ")
                print("TRY AGAIN AFTER YOU CALCULATED SOMETHING")
                print("⚠️"*48)
    elif ch==0:
        print("✴"*48)
        print("                    THANK YOU FOR VISTING THE CALCULATOR ")
        print("✴"*48)
        break 
    else:
        print("⚠️"*48)
        print("invalid choices . please enter the above given choices")
        print("⚠️"*48)
    
        
                
                    
                    
            
            

