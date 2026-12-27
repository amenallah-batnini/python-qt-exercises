from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication
def play():
    N=windows.li.text()
    if N.isdecimal()==False or len(N)<4:
        msg=N+" : entier invalide"
    elif distinct (N):
        msg=N+" est un entier distinct"
    else:
        msg=N+" n'est pas un entier distinct"
    windows.rs.setText(msg)


def distinct(N):
    i=0
    ok=True
    while i<len(N) and ok:
        if N.find (N[i])!=i:
            ok=False
        else:
            i=i+1
    return ok

app = QApplication([])
windows = loadUi ("Interface_Distinct.ui")
windows .show()
windows .pu.clicked.connect (play)
app.exec_()