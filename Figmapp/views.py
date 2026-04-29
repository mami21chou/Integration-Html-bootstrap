from django.shortcuts import render

def entrepot (resquest):
    return render(resquest,'entrepot.html')

def accueil(resquest):
    return render(resquest, 'accueil.html')



def home(resquest):
    return render(resquest, 'home.html')



def commande(resquest):
    return render(resquest,'commande.html')


def formulaire(resquest):
    return render(resquest,'formulaire.html')


def neworder(resquest):
    return render(resquest, 'NewOrder.html')



def code(resquest):
    return render(resquest, 'code.html')