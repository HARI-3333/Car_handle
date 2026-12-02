import pygame
import random
import time

pygame.init()
t = pygame.time.Clock()

# Game display
bg = pygame.display.set_mode((1400, 800))

# Colors
red = (255, 0, 0)
green = (0, 150, 0)
black = (0, 0, 0)
white = (255, 255, 255)
bb = (80, 80, 80)

# Load your original menu & car images
photo = pygame.image.load("image/home_page.jpg")
car_image = pygame.image.load("image/hero_car.png")
car_image = pygame.transform.scale(car_image, (50, 100))
enmy_cars = pygame.image.load("image/enemy_car.png")
enmy_cars = pygame.transform.scale(enmy_cars, (50, 100))


def message(size, mess, xpos, ypos, color=black):
    font = pygame.font.SysFont(None, size)
    render = font.render(mess, True, color)
    bg.blit(render, (xpos, ypos))


def draw_road(line_y):
    # Green grass on left and right sides (replaces the 2 side photos)
    bg.fill(green)
    # Gray road in the center
    pygame.draw.rect(bg, bb, (180, 0, 990, 800))
    # Moving white road lines
    for y in range(-100, 800, 100):
        pygame.draw.rect(bg, white, (670, y + line_y, 12, 50))


def car(x, y):
    bg.blit(car_image, (x, y))


def enmy_car(xpos, ypos):
    bg.blit(enmy_cars, (xpos, ypos))


def button(x_button, y_button, messb):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()

    if x_button < mouse[0] < x_button + 490 and y_button < mouse[1] < y_button + 70:
        pygame.draw.rect(bg, (160, 160, 160), [x_button, y_button, 490, 70])
        message(100, messb, x_button, y_button)
        if click == (1, 0, 0):
            return True
    else:
        pygame.draw.rect(bg, white, [x_button, y_button, 490, 70])
        message(100, messb, x_button, y_button)

    return False


def car_crash(x, xpos, y, ypos):
    # Simple rectangle collision check
    player_rect = pygame.Rect(x, y, 50, 100)
    enemy_rect = pygame.Rect(xpos, ypos, 50, 100)

    if player_rect.colliderect(enemy_rect):
        message(100, "BOOM", 600, 350, red)
        pygame.display.update()
        time.sleep(1)
        return True
    return False


def cr():
    x = 700
    y = 650
    x1 = 0
    xpos = random.randrange(180, 1120)
    ypos = -100
    line_y = 0
    score = 0

    while True:
        for i in pygame.event.get():
            if i.type == pygame.QUIT:
                pygame.quit()
                quit()
            if i.type == pygame.KEYDOWN:
                if i.key == pygame.K_LEFT:
                    x1 = -10
                elif i.key == pygame.K_RIGHT:
                    x1 = 10
            if i.type == pygame.KEYUP:
                if i.key == pygame.K_LEFT or i.key == pygame.K_RIGHT:
                    x1 = 0

        x = x + x1
        ypos += 8
        line_y = (line_y + 8) % 100

        # Draw road, cars, and score
        draw_road(line_y)
        car(x, y)
        enmy_car(xpos, ypos)
        message(50, "Score: " + str(score), 20, 20, white)

        # Check road edge crash
        if x < 180 or x + 50 > 1170:
            message(100, "Game Over", 520, 350, red)
            pygame.display.update()
            time.sleep(1)
            return

        # Respawn enemy car & add score
        if ypos >= 800:
            xpos = random.randrange(180, 1120)
            ypos = -100
            score += 10

        # Check car crash
        if car_crash(x, xpos, y, ypos):
            return

        t.tick(50)
        pygame.display.update()


def play():
    while True:
        bg.blit(photo, (0, 0))

        if button(100, 30, "Let's Go HERO"):
            cr()
        if button(100, 110, "QUIT"):
            pygame.quit()
            quit()

        for i in pygame.event.get():
            if i.type == pygame.QUIT:
                pygame.quit()
                quit()

        pygame.display.update()


play()
pygame.quit()
quit()