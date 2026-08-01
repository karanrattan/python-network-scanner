import subprocess  
print("WELCOME TO NETWORK SCANNER MACHINE ")
while True: 
    target=input("enter your target ip  :  ")
    print("CHOOSE YOUR SCANNING PART ")
    a="ping scan " 
    b="port scan "
    c="operating system scan "
    d="system detection scan"
    e="exit "
    print(a)
    print(b)
    print(c)
    print(d)
    print(e)
    option=input("ENTER YOUR OPTION [a,b,c,d,or e] :   ")
    if option=="a":
        subprocess.run(["nmap","-sn",target])
    elif option=="b":
        subprocess.run(["nmap","-p-",target])
    elif option=="c":
        subprocess.run(["nmap","-o","-pn",target])
    elif option=="d":
        subprocess.run(["nmap","-sV",target])
    elif option=="e":
        print("exiting ..... ")
        break 
    else:
        print("invalid optionn")

print("end of the process ")