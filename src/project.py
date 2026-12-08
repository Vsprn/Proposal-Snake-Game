import pygame
import random

width, height = 640, 480
pixel_size = 20

#Initialization
pygame.init()
win = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()
teleport_walls = False
snake_pos = [[width // 2, height // 2]]
snake_speed = [0, pixel_size]
head_angle = 270
snake_head_img = pygame.image.load("snake_head.png").convert_alpha()
snake_head_img = pygame.transform.scale(snake_head_img, (pixel_size, pixel_size))

#placeholder graphics
pygame.font.init()
score_font = pygame.font.SysFont("Heavitas", 20)
score = 0

white = (107, 154, 91)
green = (170, 192, 93)


def generate_item():
    while True:
        x = random.randint(0, (width - pixel_size) // pixel_size) * pixel_size
        y = random.randint(0, (height - pixel_size) // pixel_size) * pixel_size
        item_pos = [x, y]
        if item_pos not in snake_pos:
            return item_pos
        
item_pos = generate_item()

def draw_objects():
    win.fill((40, 58, 99))

    head_x, head_y = snake_pos[0]

    rotated_head = pygame.transform.rotate(snake_head_img, head_angle)
    win.blit(rotated_head, (head_x, head_y))

    for pos in snake_pos[1:]:
        pygame.draw.rect(
            win, white, pygame.Rect(pos[0], pos[1], pixel_size, pixel_size)
        )

    pygame.draw.rect(
        win, green, pygame.Rect(item_pos[0], item_pos[1], pixel_size, pixel_size)
    )
    score_text = score_font.render(f"Score: {score}", True, white)
    win.blit(score_text, (10, 10))

def update_snake():
    global item_pos, score
    new_part = [
        snake_pos[0][0] + snake_speed[0], 
        snake_pos[0][1] + snake_speed[1]
    ]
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

def game_over(): 
    if teleport_walls:
        return snake_pos[0] in snake_pos[1:]

    return (
        snake_pos[0] in snake_pos[1:]
        or snake_pos[0][0] > width - pixel_size
        or snake_pos[0][0] < 0
        or snake_pos[0][1] > height - pixel_size
        or snake_pos[0][1] < 0
    )



def game_over_screen():
    global score
    game_over_font = pygame.font.SysFont("Heavitas", 40)
    info_font = pygame.font.SysFont("Heavitas", 20)
    game_over_text = game_over_font.render(f"GAME OVER - Score: {score}", True, white)
    restart_text = info_font.render("Press R to Restart", True, white)
    quit_text = info_font.render("Press Q to Quit", True, white)
    win.fill((40, 58, 99))
    win.blit(
        game_over_text,
        (
            width // 2 - game_over_text.get_width() // 2,
            height // 2 - game_over_text.get_height() // 2 - 40,
            ),
    )
    win.blit(
        restart_text,
        (
            width // 2 - restart_text.get_width() // 2,
            height // 2 + 20
        )
    )
    win.blit(
        quit_text,
        (
            width // 2 - quit_text.get_width() // 2,
            height // 2 + 60
        )
    )
    pygame.display.update()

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

def run():
    global snake_speed, snake_pos, item_pos, score

    snake_pos = [[width // 2, height // 2]]
    snake_speed = [0, pixel_size]
    item_pos = generate_item()
    score = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        global head_angle

        # Movement controls 
        if keys[pygame.K_UP] and snake_speed[1] != pixel_size:
            snake_speed = [0, -pixel_size]
            head_angle = 0
        elif keys[pygame.K_DOWN] and snake_speed[1] != -pixel_size:
            snake_speed = [0, pixel_size]
            head_angle = 180
        elif keys[pygame.K_LEFT] and snake_speed[0] != pixel_size:
            snake_speed = [-pixel_size, 0]
            head_angle = 90
        elif keys[pygame.K_RIGHT] and snake_speed[0] != -pixel_size:
            snake_speed = [pixel_size, 0]
            head_angle = 270

        # Game updates
        draw_objects()
        update_snake()

        if game_over():
            game_over_screen()
            break

        pygame.display.update()
        clock.tick(15)

    pygame.quit()
        


if __name__ == '__main__':
    run()