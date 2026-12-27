from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication
def premier (x):
    nb=0
    for i in range (1,x+1):
        if x%i ==0:
            nb=nb+1
    return nb==2
def semipremier (x):
    OK=False
    i=2
    while i <=x//2 and OK ==False:
        if (x%i==0) and premier (i) and premier (x//i):
            OK=True
        else:
            i=i+1
    return OK
def play ():
    N=windows.li.text()
    if N.isdecimal()==False or int(N)<=2:
        msg="Verifier introduire un nombre>2"
    elif semipremier(int(N)):
        msg=N+" est semipremier"
    else:
        msg=N+" n'est pas semipremier"
    windows.re.setText(msg)
app = QApplication([])
windows = loadUi ("interfacesemipremier.ui")
windows.show()
windows.bt.clicked.connect (play)
app.exec_()
