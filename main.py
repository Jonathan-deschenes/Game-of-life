import pygame
import numpy as np
import time
import random

pygame.init()

# Grandeur et largeur ecran
GRANDEUR, HAUTEUR = 1280, 720
# Grandeur tuile
GRANDEUR_TUILE = 6
# Grandeur et largeur cellule
GRANDEUR_GRILLE = GRANDEUR // GRANDEUR_TUILE
HAUTEUR_GRILLE = HAUTEUR // GRANDEUR_TUILE

# Couleur cellule vivante ou morte
COULEUR_ARRIERE_PLAN = (0, 0, 0)
COULEUR_GRILLE = (30, 30, 30)
COULEUR_CELLULE_MORTE = (0, 0, 0)
COULEUR_CELLULE_VIVANTE = (255, 255, 255)

screen = pygame.display.set_mode((GRANDEUR, HAUTEUR))
pygame.display.set_caption("Game of Life")
clock = pygame.time.Clock()


def Afficher_grille():
    for rangee in range(HAUTEUR_GRILLE + 1):
        pygame.draw.line(screen, COULEUR_GRILLE,
                         (0, rangee * GRANDEUR_TUILE), (GRANDEUR, rangee * GRANDEUR_TUILE))

    for colonne in range(GRANDEUR_GRILLE + 1):
        pygame.draw.line(screen, COULEUR_GRILLE,
                         (colonne * GRANDEUR_TUILE, 0), (colonne * GRANDEUR_TUILE, HAUTEUR))

# Fonction pour mettre a jour l'affichage et simuler les cellules


def mise_a_jour_affichage(screen, cells, grandeur_tuile, avec_progres=False):
    cellule_mise_a_jour = np.zeros((cells.shape[0], cells.shape[1]))

    for rangee, colonne in np.ndindex(cells.shape):
        vivante = np.sum(
            cells[rangee-1:rangee+2, colonne-1:colonne+2]) - cells[rangee, colonne]
        couleur = COULEUR_ARRIERE_PLAN if cells[rangee,
                                                colonne] == 0 else COULEUR_CELLULE_VIVANTE

        if cells[rangee, colonne] == 1:
            if vivante < 1 or vivante > 3:
                if avec_progres:
                    couleur = COULEUR_CELLULE_MORTE
            elif 2 <= vivante <= 3:
                cellule_mise_a_jour[rangee, colonne] = 1
                if avec_progres:
                    couleur = COULEUR_CELLULE_VIVANTE
        else:
            if vivante == 3:
                cellule_mise_a_jour[rangee, colonne] = 1
                if avec_progres:
                    couleur = COULEUR_CELLULE_VIVANTE

        pygame.draw.rect(screen, couleur, (colonne * grandeur_tuile,
                         rangee * grandeur_tuile, grandeur_tuile - 1, grandeur_tuile - 1))

    return cellule_mise_a_jour


def main():
    # Initialisation grille de cellule
    cells = np.zeros((HAUTEUR_GRILLE, GRANDEUR_GRILLE))

    # Création 50% cellule vivante aléatoire
    cells[np.random.random(cells.shape) < 0.5] = 1

    while True:
        for event in pygame.event.get():
            # Fermeture du logiciel
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        screen.fill(COULEUR_ARRIERE_PLAN)

        cells = mise_a_jour_affichage(screen, cells, GRANDEUR_TUILE)
        Afficher_grille()
        pygame.display.flip()

        clock.tick(20)


if __name__ == "__main__":
    main()
