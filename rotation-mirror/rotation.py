from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication

def play():
    ch=win.li_2.text()
    if ch=="":
        win.res.setText("veuillez introduire une chaine")
    elif len(ch)>=10 or verif(ch)==False:
        win.res.setText("Veuillez introduire une chaine valide!")
    else:
        ch1=rotation(ch)
        ch2=Miroir(ch1)
        win.res.setText("la chaine cryptée : "+ch2)
def verif(ch):
    i=0
    
    OK=True
    while i<len(ch) and OK:
        if "a"<=ch[i]<="z":
            i=i+1
        else:
            OK=False
    return OK

def Miroir(ch):
    ch1=" "
    for i in range(len(ch)):
        ch1=ch[i]+ch1
    return ch1

    
def rotation(ch):
    res=" "
    for i in range(len(ch)):
        res=res+chr(97+(ord(ch[i])-97+13)%26)
    return(res)
                

app = QApplication([])
win = loadUi ("rotationmiroir.ui")
win.show()
win.bt.clicked.connect (play)
app.exec_()