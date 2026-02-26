import numpy as np
import cv2
import glob
import os
from pretraitement import pretraitement,pretraitement_complexe,pretraitement_echelle
from detection_ellipse import detection_ellipse, detection_ellipse_complexe


#fonction principale
def poinconnage(images_list): 
    
    #initalisation compteur
    compteur =0
    
    #parcours des images
    for im in images_list:
        
        #ouverture de l'image courante
        image = cv2.imread(im)
        
        #pretraitement simple
        gray=pretraitement(image)
        blurr=cv2.medianBlur(gray, 15)
        color=cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        
        #detection ellipses simple
        ellipses,area= detection_ellipse(blurr,color,image)
        
        #si aucune ellipse correcte trouvé
        if not len(ellipses):
            #pretraitement complexe
            gray=pretraitement_complexe(image)
            blurr=cv2.medianBlur(gray, 15)
            color=cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
            
            #detection ellipses complexe
            ellipses,area= detection_ellipse_complexe(blurr,color,image)
        
        #denomination du fichier
        file_name = '/scale.txt'
        
        #recherche si le fichier existe déja
        if os.path.exists(folder+file_name):
            #si oui affiche qu'il existe
            print("File '{}' already exists.".format(file_name))
        
            # ouvre le fichier en mode lecture
            with open(folder+file_name, 'r') as file:
                # récupère l'echelle
                pix_mm=float(file.read())
                print("pixel/mm = ",pix_mm)
        
        #si non il recupère l'echelle
        else:
            print("File '{}' does not exist yet.".format(file_name))
            
            #pretraitement pour trouver l'echelle
            gray2=pretraitement_echelle(image)
            
            cv2.imwrite("test.jpg",gray2)
            
            #detection contour sur le dixième bas de l'image
            edges = cv2.Canny(gray2, 100, 150, apertureSize=3)
            moitie = int(edges.shape[0]-edges.shape[0]/9)
            contours, hierarchy = cv2.findContours(edges[moitie:,:], cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            #initialisation contours filtrés
            filtered_contours = []
            
            #initialisation seuil de droiture
            threshold=0.98
            
            #taille minimum contour
            min_contour_length = 300
            
            #taille min et  max pour l'abscisse
            min_xvalue=800
            max_xvalue=800
            
            #parcours les contours trouvés
            for contour in contours:
                #test si le point d'abscisse est le max ou min
                #et l'enregistre si c'est le cas
                if min(contour[:,0,0]) < min_xvalue:
                    min_xvalue=min(contour[:,0,0])
                    contourmin=contour
                if max(contour[:,0,0]) > max_xvalue:
                    max_xvalue=max(contour[:,0,0])
                    contourmax=contour
                
                #recupère la taille de l'image
                rows, cols = image.shape[:2]
                
                #essaye de faire correspondre une ligne avec le contour
                [vx, vy, x, y] = cv2.fitLine(contour, cv2.DIST_L2, 0, 0.01, 0.01)
                
                # Calcul la longueur
                contour_length = cv2.arcLength(contour, True)
                
                #filtre les contours en fonction de la rectitude et de leur longueur
                if (abs(vx) > threshold or abs(vy) > threshold) and (contour_length > min_contour_length):
                    filtered_contours.append(contour)
                
                
            #affiche le nombre contour avant filtrage
            print("\nnombre de contour détecter avant filtrage = ",len(contours))
            a=len(filtered_contours)
            
            #affiche le nombre contour après filtrage
            print("\nnombre de contour détecter après filtrage = ",a)
            
            #calcul la longueur en pixel entre les deux graduations les plus éloignés
            longueur = max_xvalue-min_xvalue
            
            #affiche la longueur en pixel et les deux abscisse concernés
            print("\nlongeur entre les deux trait maximums = ",longueur,"\nmax= ",max_xvalue,"\tmin= ",min_xvalue)
            
            #calcul le nombre de pixel/mm et l'affiche
            pix_mm=longueur/((a-1)*0.5)
            print("\npixels/mm = ",pix_mm)
            
            #prend la partie de l'image basse utilisé pour les graduation et la replace sur l'image
            imagebasse=image[moitie:,:,:]
            cv2.drawContours(imagebasse, [contourmax,contourmin], -1, (0, 255, 0), 2)
            image[moitie:,:]=imagebasse
            
            #enregistre l'echelle
            with open(folder+file_name, 'a+') as file:
                # Write the variable value to the file
                file.write(str(pix_mm))
                file.write("\n")
            
        
        #Calcul de l'aire de poinconnage
        aire=area/(pix_mm)**2
        print("\nL'aire de poinconnage est de ", round(aire,3),"mm² \n\n")
    
        #incrémentation du compteur
        compteur+=1
        
        #enregistrement de l'aire
        with open(folder+'/aires.txt', 'a+') as file:
            # Write the variable value to the file
            file.write(str(aire))
            file.write("\n")
        
        
        #enregistrement de l'image avec l'ellipse et de l'image utilisé pour la trouvé
        cv2.imwrite(folder+'/im_ellipse_'+str(compteur)+'.jpg',image)
        cv2.imwrite(folder+'/im_ellipse_'+str(compteur)+'_gray.jpg',color)

#definition dossier comportant les fichiers avec les images a traiter
folder_list=glob.glob("C:/Users/mathi/OneDrive/Documents/S8/VIME/Project/2*")

#boucle sur les fichiers
for folder in folder_list[:1]:
    
    #definition de la liste des images
    image_list=glob.glob(folder+"/*.jpg")
    
    #appel fonction principale
    poinconnage(image_list[:1])
