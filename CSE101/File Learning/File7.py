Rfile = open ("dataFloat.txt","r")
total = 0.0
count = 0
listD=[]
for char in Rfile:
    charS=char.strip()
    if charS!="":
        taka = float(charS)
        listD.append(taka)
Wfile = open ("dataFloatO.txt","w")        
for i in listD:
    Wfile.write("%17.2f\n"%i)
    total += i
Wfile.write("--------------\n")
Wfile.write("Total: %10.2f\n"%total)
Wfile.write("Avrage: %9.2f\n"%(total/len(listD)))
Wfile.close
Rfile.close