



#import os
#
#
#
#while True:
#    
#    print("welcome.")
#    form=input("1.esm 2.phone 3.email 4.exit:")
#    if form=="1":
#        while True:
#            name=input("esm:")
#            if name=="":
#                
#                
#                os.system("cls")
#                print("esm vared kon")
#                continue
#            if name.isspace()==True:
#                
#                os.system("cls")
#                print("oskol khodeti esm bede baba .")
#                continue
#            if name.isdigit()==True:
#                
#                os.system("cls")
#                print("esm ghable ghabool nist.")
#                continue
#            if name.isalpha()==True:
#                
#                os.system("cls")
#                print("esm ok ")
#                break  
#    if form == "2":        
#        while True:
#            phone=input("phone:")
#            if len(phone)==11 and phone.isdigit()==True and phone.startswith("09")==True and phone.isalpha!=True:
#                
#                os.system("cls")
#                print("phone ok ")
#                break
#            else:
#                
#                os.system("cls") 
#                print("phone not ok ")     
#                continue
#            
#    if form=="3":
#        while True:
#            email=input("email bezan:")
#            if email.endswith("@gmail.com")==True or email.endswith(" ")==True:
#                
#                os.system("cls")
#                print("email ok ")
#                break
#            else:
#                continue
#    if form=="4":
#        break
#    else:
#        break
                    
                    
                    
            

import os 
from math import ceil 

while True:
    
    print("wlcome to cafe restooran chakavak ")
    
    menu_cafe_restooran_chakavak=input("1.cafe shop  2.restooran 3.exit:")
    while True:
        match menu_cafe_restooran_chakavak:
            case"1":
                menu_cafe_chakavak=input("1.esperso  200    2. late 340   3.exit:")
                
                
                match menu_cafe_chakavak:
                    case"1":
                        tedad_esperso=int(input("tedad esperso:"))
                        mablagh_espersoo=200*tedad_esperso*1.1
                        print(ceil(mablagh_espersoo))
                        os.system("cls")
                        continue
                    case "2":
                        tedad_late=int(input("tedad late:"))
                        mablagh_late=340*tedad_late*1.1
                        print(ceil(mablagh_late))
                        
                        continue
                    case "3":
                        break
                    
            case "2":
                menu_restooran_chakavak=input("1.joje  1200   2.barg   2850   3.exit:")
                match menu_restooran_chakavak:
                    case "1":
                        tedad_jooje=int(input("tedad jooje:"))
                        mablagh_jooje=1200*tedad_jooje*1.1
                        print(ceil(mablagh_jooje))
                        
                        continue
                        
                    case "2":
                        tedad_barg=int(input("tedad barg:"))
                        mablagh_barg=2850*tedad_barg*1.1
                        print(ceil(mablagh_barg))
                        
                        continue
            
            case "3":
                print("mamnoon az in ke in ja boodi gole man .")
                
                break
    break















