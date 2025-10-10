#### Imports et définition des variables globales

FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    l = []
    # ouvrir le fichier en lecture
    with open(filename, mode='r', encoding='utf8') as f:
        # on parcourt f ligne par ligne
        for ligne in f:
            #Découper les lignes avec split(';') pour séparer les éléments.
            t=ligne.split(";")
            # liste de str devient int
            list_int = []
            for i in t:
                list_int.append(int(i))
            l.append(list_int)
    return l

def get_list_k(data, k):
    return data[k]

def get_first(l):
    #retourne le premier element de la liste
    return l[0]

def get_last(l):
    #retourne le dernier element de la liste
    return l[-1]

def get_max(l):
    #retourne le maximum de la liste
    return max(l)

def get_min(l):
    #retourne le minimum de la liste
    return min(l)

def get_sum(l):
    #retourne la somme des éléments de la liste
    return sum(l)


#### Fonction principale


def main():
    "permet d'afficher le programme"

    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(i, l)
    k = 37
    print(k, get_list_k(data, k))


if __name__ == "__main__":
    main()
