import numpy as np
import cv2

#definition fonction pretraitement complexe (quand le traitement simple ne suffit pas) 
def pretraitement_complexe(image):
    
    print("\033[0;31mtraitement complexe requis\033[0m")
    
    #applicatioon d'un flou
    first_blur=cv2.GaussianBlur(image, (25, 25), 20)

    #boucle d'application de la fonction de masque complexe
    for i in range(first_blur.shape[0]):
        for j in range(first_blur.shape[1]):
            first_blur[i,j]=etirement_complexe(first_blur[i,j])
            
    #formatage de la matrice obtenue
    first_blur=np.uint8(first_blur)
    gray = cv2.cvtColor(first_blur, cv2.COLOR_BGR2GRAY)
    
    return gray

#fonction d'étirement liée au prétraitement complexe
def etirement_complexe(RGB):
    
    #séparation des canneaux et formatage
    [R,G,B]=(RGB)
    [R,G,B]=[float(R),float(G),float(B)]
    
    #définition des seuils
    val_max=[90,90,110]
    dev_max=40
    diff=30
    
    #calcul des différence intercanneaux
    D=[abs(R-G),abs(R-B),abs(G-B)]
    
    #calcul en fonction des seuils de l'application d'une fonction aux canneaux
    if (all(RGB[i] < val_max[i] for i in range(len(RGB)))) and (all(value < dev_max for value in D)):
        RGB=np.divide(RGB,2)

    elif (all(RGB[i] > val_max[i]+diff for i in range(len(RGB)))) and ((all(RGB[i] < val_max[i] for i in range(len(RGB)))) or (all(value < dev_max for value in D))):
        RGB= np.subtract(RGB,val_max)

    else:
        RGB=[255,255,255]
    
    return np.uint8(RGB)


#fonction de pretraitement simple
def pretraitement(image):
    
    #augmentation du contraste
    lab_p = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    lab=cv2.GaussianBlur(lab_p, (25, 25), 30)
    l_channel, a_channel, b_channel = cv2.split(lab)
    
    
    # application d'une fonction etirement au channel de luminosité
    new_l = np.vectorize(etirement)(l_channel)
    new_l=np.uint8(new_l)
    
    #valeurs neutres sur les autres channels
    new_a = np.where(1==1, 0, l_channel)
    new_b = np.where(1==1, 0, l_channel)
    
    #fusion des canneaux
    new_lab= cv2.merge((new_l, new_a, new_b))
    
    #changement de colorspace
    color = cv2.cvtColor(new_lab, cv2.COLOR_LAB2BGR)
    gray = cv2.cvtColor(color, cv2.COLOR_BGR2GRAY)
    
    return gray


def etirement(valeur):
    
    #définition d'un seuil
    valeurmin=110
    valeurmax=valeurmin+40
    
    #application du seuil avec un gradient a la limite
    if (valeur > valeurmin) and (valeur < valeurmax):
        valeur=max(np.exp((valeur-valeurmin)/valeur),255)
    elif valeur <= valeurmin:
        valeur=0
    else:
        valeur=255
        
    
    return valeur

#fonction de pretraitement simple
def pretraitement_echelle(image):
    
    #augmentation du contraste
    lab_p = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    lab=cv2.GaussianBlur(lab_p, (15, 15), 0)
    l_channel, a_channel, b_channel = cv2.split(lab)
    
    
    # application d'une fonction etirement au channel de luminosité
    new_l = np.vectorize(etirement_echelle)(l_channel)
    new_l=np.uint8(new_l)
    
    #valeurs neutres sur les autres channels
    new_a = np.where(1==1, 0, l_channel)
    new_b = np.where(1==1, 0, l_channel)
    
    #fusion des canneaux
    new_lab= cv2.merge((new_l, new_a, new_b))
    
    #changement de colorspace
    color = cv2.cvtColor(new_lab, cv2.COLOR_LAB2BGR)
    gray = cv2.cvtColor(color, cv2.COLOR_BGR2GRAY)
    
    return gray


def etirement_echelle(valeur):
    
    #définition d'un seuil
    valeurmin=100
    valeurmax=valeurmin+10
    
    #application du seuil avec un gradient a la limite
    if (valeur > valeurmin) and (valeur < valeurmax):
        valeur=max(np.exp((valeur-valeurmin)/valeur),255)
    elif valeur <= valeurmin:
        valeur=0
    else:
        valeur=255
    
    return valeur
