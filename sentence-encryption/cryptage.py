from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication
def play():
    ch=windows.li.text()
    if verif(ch)==False:
        windows.rs.setText("Erreur ! Saisir une phrase valide")
    else:
        ph=cryptage(ch)
        windows.rs.setText(ph)
def verif(ch):
    i=0
    test=True
    while test and i<len(ch):
        if("A"<=ch[i].upper()<="Z" or ch[i]==" ") and ch.find("  ")==-1:
            i=i+1
        else:
            test=False
    return test
def cryptage(ch):
    p=1
    ph=" "
    for i in range(len(ch)):
        if ch[i]==" ":
            ph=ph+" "
            p=p+1
        elif ord(ch[i].upper())+p<=ord("Z"):
            ph=ph+chr(ord(ch[i])+p)
        else:
            ph=ph+chr(ord(ch[i])+p-26)
    return ph
def refaire():
    windows.li.clear()
    windows.rs.clear()
        

app = QApplication([])
windows = loadUi ("inter_phrase.ui")
windows.show()
windows.pu.clicked.connect (play)
windows.bt2.clicked.connect (refaire)
app.exec_()