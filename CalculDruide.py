"""
Implémente un calculateur simple en notation polonaise inversée (RPN).
Gère les opérations de base et la saisie utilisateur.
"""
from typing import Union

class Pile:
    """Une classe pour gérer une pile."""
    
    def __init__(self):
        """Initialise la pile """
        self.elements = []
    
    def empiler(self, element):
        """Ajoute un élément au sommet de la pile"""
        self.elements.append(element)
        
    def depiler(self):
        """ Retire et retourne l'élément au sommet de la pile """
        return self.elements.pop()
        
    def est_vide(self) -> bool:
        """Retourne Vrai si la pile est vide."""
        return len(self.elements) == 0
        
    def __len__(self) -> int:
        """Permet d'utiliser len(pile) directement sur l'objet."""
        return len(self.elements)
        
    def __repr__(self) -> str:
        """Permet d'afficher la pile (utile pour le message d'erreur)"""
        return f"Pile({self.elements})"

# Dictionnaire global des opérations 
OPERATIONS = {
    '+': lambda a, b: a + b,
    '-': lambda a, b: a - b,
    '*': lambda a, b: a * b,
    '/': lambda a, b: a // b, 
}

def appliquer_operation(pile: Pile, operateur: str):
    """Dépile les opérandes, applique l'opération et empile le résultat."""
    operande_2 = pile.depiler()
    operande_1 = pile.depiler()
    
    # Vérification de la division par zéro
    if operateur == '/' and operande_2 == 0:
        raise ValueError("Division par zéro impossible")
    
    resultat = OPERATIONS[operateur](operande_1, operande_2)
    
    pile.empiler(resultat)

def traiter_jeton(jeton: str, pile: Pile):
    """ Traite un 'jeton' : l'empile si c'est un nombre, ou applique l'opération """
    try:
        nombre = int(jeton)
        pile.empiler(nombre)
    except ValueError as e:  # <-- MODIFIÉ pour W0707
        if jeton in OPERATIONS:
            appliquer_operation(pile, jeton)
        else:
            # On chaîne l'exception 'e' (l'échec du int())
            raise ValueError(f"Jeton inconnu : '{jeton}'") from e

def calcul_druide(expression: str) -> Union[float, int, str]:
    """  Fonction principale qui orchestre le calcul et gère les erreurs   """
    pile_de_calcul = Pile()
    
    jetons = expression.split()
    if not jetons:
        return "ERREUR: Aucune expression saisie."

    try:
        for un_jeton in jetons:
            traiter_jeton(un_jeton, pile_de_calcul)
        
        if len(pile_de_calcul) != 1:
            raise ValueError(f"Expression mal formée, la pile finale est {pile_de_calcul}")
            
        return pile_de_calcul.depiler()

    except (ValueError, IndexError) as e:
        return f"ERREUR: {e}"

def gerer_saisie():
    """  Fonction qui gère la boucle de saisie de l'utilisateur   """
    print("--- Calculateur du Druide ---")
    print("(Tapez 'quitter' pour arrêter)")

    test = True
    while test:
            expression_saisie = input("\nEntrez votre calcul : ")
            
            if expression_saisie.lower() == "quitter":
                print("FIN")
                test = False
            else:
                resultat = calcul_druide(expression_saisie)
                print(f"Résultat -> {resultat}")

if __name__ ==  "__main__":
    gerer_saisie()
