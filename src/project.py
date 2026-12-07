import pygame
import random

width, height = 800, 600
pixel_size = 30

#Initialization
pygame.init()
win = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()
teleport_walls = True
snake_pos = ((width//2. height//2))
snake_speed = (0, pixel_size)

#placeholder graphics
pygame.font.init()
score_font = pygame.font.SysFont("consolas", 20)
score = 0

white = (255, 255, 255)
green = (0, 255, 0)

def generate_item():
    while True:
        x = random.randint(0, (width - pixel_size) // pixel_size) * pixel_size
        y = random.randint(0, (height - pixel_size) // pixel_size) * pixel_size
        item_pos = (x, y)
        if item_pos not in snake_pos:
            return item_pos
        item_pos = generate_item

def draw_objects():
    win.fill((0, 0, 0))
    for pos in snake_pos:
        pygame.draw.rect(win, white, pygame.Rect(pos[0], pos[1], pixel_size, pixel_size))
    pygame.draw.rect(win, green, pygame.Rect(item_pos[0], item_pos[1], pixel_size,))
    score_text = score_font.render(f"Score: {score}", True white)
    win.blit(score_text, (10, 10))

def update_snake():
    global item_pos, score
    new_part = (snake_pos[0][0] + snake_speed[0], snake_pos[0][1] + snake_speed[1])
    if teleport_walls:
        if new_part[0] >= width:
            new_part[0] = 0
        elif new_part[0] < 0:
            new_part[0] = width - pixel_size
        if new_part[1] >= height:
            new_part[1] = 0
        elif new_part[1] < 0:
            new_part[1] = height - pixel_size
    if new_part == item_pos:
        item_pos = generate_item()
        score += 1
    else:
        snake_pos.pop()
    snake_pos.insert(0, new_part)

def run():
    global snake_speed, snake_pos, item_pos
    snake_pos = ((width//2, height//2))
    snake_speed = (0, pixel_size)
    item_pos = generate_item()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                keys = pygame.key.get_pressed()
                for key in keys:
                    if keys(pygame.K_UP):
                        if snake_speed[1] == pixel_size:
                            continue
                        snake_speed = [0, -pixel_size]
                    if keys(pygame.K_DOWN):
                        if snake_speed[1] == -pixel_size:
                            continue
                        snake_speed = [0,pixel_size]
                    if keys (pygame.K_LEFT):
                        if snake_speed[0] == pixel_size:
                            continue
                        snake_speed = (-pixel_size, 0)
                    if keys(pygame.K_RIGHT):
                        if snake_speed[0] == -pixel_size:
                            continue
                        snake_speed = (pixel_size, 0)
                    if game_over():
                        game_over_screen
                        return
                    update_snake()
                    draw_objects()
                    pygame.display.update()
                    clock.tick(15)

def game_over(): 
    if teleport_walls:
        return snake_pos[0] in snake_pos[1:]
    else: 
        return snake_pos[0] in snake_pos[1:] or \
        snake_pos[0][0] > width - pixel_size or \
        snake_pos[0][0] < 0 or \
        snake_pos[0][1] > height - pixel_size or \
        snake_pos[0][1] < 0
def game_over_screen():
    global score
    win.fill((0, 0, 0))
    game_over_font = pygame.font.Sysfont("consolas", 50)
    game_over_text = game_over_font.render(f"GAME OVER Score: {score}", True, white)
    win.blit(game_over_text, (width // 2 - game_over_text.get_width() // 2, height // 2 - game_over_text.get_height() // 2))
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    run()
                    return
                elif event.key == pygame.K_q:
                    pygame.quit()
                    return


if __name__ == '__main__':
    run()