import pygame
from pygame import draw, display, font
from random import randint

pygame.init()
screen = display.set_mode((800, 500))
display.set_caption("simulation screen")
myFont = font.SysFont("algerian", 15)
screenHeight = screen.get_height()

rolls = 3000
sides = 6
bar1 = 0
bar2 = 0
bar3 = 0
bar4 = 0
bar5 = 0
bar6 = 0
bar7 = 0
currentRoll = 0

# function to return random integer
def rollDice(numOfSides):
    return randint(1, numOfSides + 1)

# draw each bar according to it's current hight
def drawBar(h1, h2, h3, h4, h5, h6, h7):
    screen.fill("black")
    side1 = pygame.Rect(50, 0, 50, h1)
    draw.rect(screen, "red", side1)
    textSurface = myFont.render("side 1", True, "white")
    screen.blit(textSurface, (50, h1 + 10))

    side2 = pygame.Rect(150, 0, 50, h2)
    draw.rect(screen, "blue", side2)
    textSurface = myFont.render("side 2", True, "white")
    screen.blit(textSurface, (150, h2 + 10))

    side3 = pygame.Rect(250, 0, 50, h3)
    draw.rect(screen, "green", side3)
    textSurface = myFont.render("side 3", True, "white")
    screen.blit(textSurface, (250, h3 + 10))

    side4 = pygame.Rect(350, 0, 50, h4)
    draw.rect(screen, "yellow", side4)
    textSurface = myFont.render("side 4", True, "white")
    screen.blit(textSurface, (350, h4 + 10))

    side5 = pygame.Rect(450, 0, 50, h5)
    draw.rect(screen, "orange", side5)
    textSurface = myFont.render("side 5", True, "white")
    screen.blit(textSurface, (450, h5 + 10))

    side6 = pygame.Rect(550, 0, 50, h6)
    draw.rect(screen, "pink", side6)
    textSurface = myFont.render("side 6", True, "white")
    screen.blit(textSurface, (550, h6 + 10))

    side7 = pygame.Rect(650, 0, 50, h7)
    draw.rect(screen, "purple", side7)
    textSurface = myFont.render("side 7", True, "white")
    screen.blit(textSurface, (650, h7 + 10))


while True:
    #roll dice and update hight of appropriate bar
    if currentRoll < rolls:
        roll = rollDice(sides)
        if roll == 1:
            bar1 = bar1 + 1
        elif roll == 2:
            bar2 = bar2 + 1
        elif roll == 3:
            bar3 += 1
        elif roll == 4:
            bar4 += 1
        elif roll == 5:
            bar5 += 1
        elif roll == 6:
            bar6 += 1
        elif roll == 7:
            bar7 += 1
        currentRoll += 1



    drawBar(bar1, bar2, bar3, bar4, bar5, bar6, bar7)
    display.update()


