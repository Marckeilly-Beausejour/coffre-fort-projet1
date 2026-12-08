# coffre-fort-projet1

# Livrable 1

## Descrition et fonction

#### Un système de coffre-fort intelligent RFID. Le coffre-fort s’ouvrira avec une carte RFID précise. Si le coffre est verrouillé,   une LED rouge s’affichera, si le coffre est ouvert, une LED verte s’affichera et si le coffre est bloqué en raison de trop de tentatives échouées, une LED jaune va s’afficher et un timer va apparaître sur l’écran permettant de savoir dans combien de temps on peut réessayer. Il y aura aussi un temps maximal pendant lequel le coffre peut être ouvert et après cela, une alarme va sonner pour avertir que le coffre est ouvert (un son différent de celui pour le badge refusé/accepté). Le Reed switch va permettre de savoir si la porte est ouverte ou fermée et ensuite de partir le potentiomètre. Le servo, quant à lui, est le mécanisme permettant d’ouvrir le coffre-fort. Le Traffic Light va permettre de voir l’état du coffre, vert c’est ouvert, jaune c’est en attente du compte à rebours et rouge c’est barré. Il y aura aussi un écran permettant d’afficher le compte à rebours d’ouverture, le compte à rebours du blocage et le statut après avoir scanné une carte (verrouillé/déverrouillé). Le buzzer produira une mélodie différente pour chaque état, « Bip » pour un déverrouillage, « Bip Bip » pour un échec et « Bip Bip Bip … » pour l’alarme de la porte ouverte trop longtemps.

## Liste composants 

#### Arduino
#### Capteur RFID RC522
#### Servo 
#### Reed switch
#### Potentiomètre
#### Écran LCD
#### Buzzer
#### Traffic light 
#### Breadboard
#### Source d'alimentation


## Attribution des broches 

| Composant | Broche Arduino |
|---|---|
| RFID RC522 (SDA/SS) | D10 |
| RFID RC522 (SCK) | D13 |
| RFID RC522 (MOSI) | D11 |
| RFID RC522 (RST) | D12 |
| Servo moteur | D5 |
| Buzzer | D6 |
| Reed switch | D7 |
| LED verte | D3 |
| LED jaune | D4 |
| LED rouge | D5 |
| LCD (SDA) | A4 |
| LCD (SCL) | A5 |
| Potentiomètre | A0 |

## Diagrame 

##### Le diagramme se trouve à ce lien.: 
###### https://collegemv-my.sharepoint.com/:w:/g/personal/6245604_cegepmv_ca/IQDzaP-k0uw9T6va2_D_vKH0AcZxHi4XBeS2-OAOQJNMOyU?e=OyMvbT



## Répartion des tâches 

## Mathieu 
#### Il fera l’instalation du RFID, le buzzer, traffic light et l’écran. Côté script principalement 
## Samuel 

####  Il fera la Maquette ainsi que l’instalation des câbles, l’aspect esthétique et fonctionnel du coffre, la programmation du reed switch et le moteur

# Livrable 2

## Composant nouveau 

## Servo monteur 
### À quoi sert le servo moteur ?

#### Un servo moteur permet de contrôler la position d'un axe à un angle précis. Il est utilisé dans plusieurs projets électroniques pour effectuer des mouvements contrôlés. Dans notre projet, le servo moteur servira à actionner le mécanisme de verrouillage et de déverrouillage du coffre-fort. Il changera de position selon les commandes envoyées par l'Arduino.

### Comment fonctionne-t-il ?
#### le servo moteur reçoit un signal de commande qui lui indique à quelle position il doit se déplacer. entre 
#####  0° : position de départ.
##### 90° : position intermédiaire.
##### 180° : position opposée .

#### Comment le brancher

| Fil | Fonction | Branchement dans notre projet |
|---|---|---|
| Rouge | Alimentation positive | 5 V adapté |
| Brun ou  | Masse (GND) | GND |
| Jaune ou orange | Signal de commande | D5 |

#### Souce : https://docs.arduino.cc/learn/electronics/servo-motors/ 

# Livrable 3

## Scénario principal fonctionnel

#### Le coffre-fort intelligent fonctionne à l’aide d’un lecteur RFID. Lorsqu’une carte RFID est présentée devant le lecteur, le système vérifie si son identifiant est autorisé.Si la carte est autorisée, le système active la led  verte, fait sonner le buzzer et commande le servomoteur pour déverrouiller le coffre-fort. Le capteur Reed Switch détecte ensuite l’ouverture de la porte. Lorsque le coffre est ouvert, la led  jaune s’allume et le potentiomètre détermine le temps pendant lequel le coffre peut rester ouvert. L’écran OLED affiche les différents messages selon l’état du coffre. Lorsque le temps est écoulé, le système demande de fermer le coffre. Si la porte reste ouverte, le buzzer sonne jusqu’à sa fermeture. Le servomoteur verrouille ensuite le coffre.Si une carte non autorisée est présentée, le système affiche « Accès refusé », active la led rouge et fait sonner le buzzer.

## États ou modes de fonctionnement implantés

##### Les différents états du coffre-fort sont indiqués à l’aide des led , du buzzer et de l’écran OLED.

- **Coffre verrouillé :** le servomoteur maintient le mécanisme verrouillé et l’écran affiche « Verouiller ».
- **Déverrouillage :** lorsqu’une carte autorisée est détectée, la led verte s’allume, le buzzer sonne et le servomoteur déverrouille le coffre.
- **Coffre ouvert :** le capteur Reed Switch détecte l’ouverture de la porte. La led jaune s’allume et le potentiomètre détermine le temps d’ouverture.
- **Fermeture du coffre :** lorsque le temps est écoulé, l’écran affiche « Fermez le coffre » et le buzzer sonne tant que la porte reste ouverte.
- **Accès refusé :** lorsqu’une carte non autorisée est détectée, la led rouge s’allume, le buzzer sonne et l’écran affiche « Accès refusé ».

## Gestion non bloquante des tâches

##### Le programme utilise `time.ticks_ms()` et `time.ticks_diff()` pour mesurer le temps d'ouverture du coffre sans utiliser une longue pause pour effectuer le compte à rebours.Cependant, certaines parties du programme utilisent encore `time.sleep()`, notamment le déplacement du servomoteur, les sons du buzzer et certaines temporisations. Le programme n'est donc pas entièrement non bloquant.

## Premier test complet du système

#### Le premier test complet permet de vérifier le fonctionnement des différents composants du coffre-fort et leur communication avec le programme.Les composants sont testés individuellement avant de vérifier leur fonctionnement ensemble :

- **Lecteur RFID :** vérifier la détection des cartes et l'identification de la carte autorisée.
- **Servomoteur :** vérifier le mouvement de déverrouillage et de verrouillage.
- **Capteur Reed Switch :** vérifier la détection de l'ouverture et de la fermeture de la porte.
- **Potentiomètre :** vérifier la lecture de sa valeur et son utilisation pour déterminer le temps d'ouverture.
- **led :** vérifier l'allumage des couleurs verte, jaune et rouge selon les états du coffre.
- **Buzzer :** vérifier les sons lors d'un accès autorisé, d'un accès refusé et lorsque le coffre reste ouvert.
- **Écran OLED :** vérifier l'affichage des messages pendant les différentes étapes.

#### Le test final consiste à présenter une carte RFID autorisée, ouvrir le coffre, vérifier le compte à rebours, fermer la porte et confirmer que le servomoteur verrouille le coffre. Un test avec une carte non autorisée permet également de vérifier le refus d'accès.

