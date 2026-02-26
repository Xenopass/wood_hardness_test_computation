import numpy as np
import cv2

#fonction de detection des ellipses simples
def detection_ellipse(blurr,color,image) :
    
    #detection des contours
    edges = cv2.Canny(blurr, 150, 200, apertureSize=3)
    contours, hierarchy = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    #définition des seuils pour l'aire
    min_area= 80000
    area_choosen=0
    
    #initialisation des listes
    cercle_contours=[]
    approx_list=[]
    
    #boucle de traitement des contours
    for contour in contours:
        
        #condition sur la longeur pour enlever ceux ou il est impossible de trouvé une ellipse
        
        if len(contour) >=10:
            
            #recherche d'une ellipses sur le contour
            ellipse = cv2.fitEllipse(contour)
            
            #rcupération paramètres ellipse
            (center, axes, angle) = ellipse
            center_x, center_y = center
            minor_axis_length, major_axis_length = axes
            
            #nouvelles valeur de paramètres de l'ellipse
            true_center=(int(center_x),int(center_y))
            true_axes=(int(minor_axis_length/2), int(major_axis_length/2))
            
            # Calcul de l'aire
            area = np.pi*major_axis_length*minor_axis_length/4
            
            #calcul du rayon moyen de l'ellipse
            radius = int((major_axis_length+minor_axis_length)/4)
            
            #calcul de l'eccentricité
            beta=((minor_axis_length+0.001)/(major_axis_length+0.001))**2
            eccentricity = np.sqrt(1-beta)
            
            #définition du seuil d'eccentricité
            eccentricity_threshold = 0.52
            
            #dessin du contour
            # cv2.drawContours(color, contour, -1, (0, 255, 0), 2)
            
            #verifie que la taille du contour sois correcte et l'eccentricié aussi
            if (area > min_area) and (eccentricity <= eccentricity_threshold):
                
                #affichage aire et eccentricité
                print("l'aire = ",area,"\ncoeff excentricité= ", eccentricity)
                
                area_choosen=area
                
                #enregistrement valeur ellipse
                cercle_contours.append((true_center,true_axes,angle))
                approx_list.append(contour)
                
                #definiton couleur
                color_ellipse=(0, 255, 0)
                
                #dessin cercle et ellipse
                cv2.ellipse(image, true_center,true_axes,angle, 0, 360, color_ellipse, 5)
                # cv2.circle(image,true_center,radius,(150,150,0),3)
                
        
    cv2.drawContours(image, approx_list, -1, (255, 0, 0), 2)
    
    return cercle_contours,area_choosen


#fonction de detection des ellipses complexes quand la simple ne suffit pas
def detection_ellipse_complexe(blurr,color,image) :
    
    #detection contour
    edges = cv2.Canny(blurr, 150, 200, apertureSize=3)
    contours, hierarchy = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
   
    #définition des seuils
    min_area= 30000
    area_choosen=0
    
    #initialisation liste
    cercle_contours=[]
    approx_list=[]
    
    #recherche du contour
    
    for contour in contours:
        
        #condition sur la longeur pour enlever ceux ou il est impossible de trouvé une ellipse
        
        if len(contour) >=10:
            
            #recherche d'une ellipse
            ellipse = cv2.fitEllipse(contour)
            
            #paramètre de l'ellipse
            (center, axes, angle) = ellipse
            center_x, center_y = center
            minor_axis_length, major_axis_length = axes
            
            #nouveaux paramètres
            true_center=(int(center_x),int(center_y))
            true_axes=(int(minor_axis_length/2), int(major_axis_length/2))
            
            # Calcul de l'aire
            area = np.pi*major_axis_length*minor_axis_length/4
            
            #calcul du rayon
             ###
            ## #    AMOOOOOOGUSSSS
            ####    
             # #
             
            #calcul du rayon
            radius = int((major_axis_length+minor_axis_length)/4)
            
            #calcul de l'eccentricité
            beta=((minor_axis_length+0.001)/(major_axis_length+0.001))**2
            eccentricity = np.sqrt(1-beta)
            
            # Definition du seuil d'eccentricité
            eccentricity_threshold = 0.6
            
            #dessin du contour
            # cv2.drawContours(color, contour, -1, (0, 255, 0), 2)
            
            # verification de la conformité d el'ellipse trouvé
            if (area > min_area) and (eccentricity <= eccentricity_threshold):
                
                #affichage de l'aire et de l'eccentricité
                print("l'aire = ",area,"\ncoeff excentricité= ", eccentricity)
                
                area_choosen=area
                
                #enregistrement des valeurs de l'ellipse
                cercle_contours.append((true_center,true_axes,angle))
                #enregistrement du contour
                approx_list.append(contour)
                
                #definition du contour
                color_ellipse=(0, 255, 0)
                
                #impression cercle et ellipse sur le contour
                cv2.ellipse(image, true_center,true_axes,angle, 0, 360, color_ellipse, 5)
                # cv2.circle(image,true_center,radius,(150,150,0),3)
                
                
    cv2.drawContours(image, approx_list, -1, (255, 0, 0), 2)
    
    return cercle_contours,area_choosen