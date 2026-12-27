from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication
from math import *

def premier (x):
    nb=0
    for i in range (1,x+1):
        if x%i ==0:
            nb=nb+1
    return nb==2
def Lisse (N):
    pgd=2
    for i in range (2,N+1):
         if(N%i==0)and i>pgd and premier(i):
             pgd=i
    return pgd<=sqrt(N)

def play ():
    N=windows.li.text()
    if N.isdecimal()==False or int(N)<=1:
        msg="Veuillez introduire un nombre >1"
    elif Lisse(int(N)):
        msg=N+" est un nombre lisse"
    else:
        msg=N+" n'est pas un nombre lisse"
    windows.rs.setText(msg)
app = QApplication([])
windows = loadUi ("NbrLisse.ui")
windows.show()
windows.pu.clicked.connect (play)
app.exec_()