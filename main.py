import pygame
import random

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720), pygame.SCALED | pygame.DOUBLEBUF)
clock = pygame.time.Clock()
running = True
lost = False

gravity = 500
max_spd = 50
bird_radius = 30
bird_spd = 0
bird_rect = pygame.Rect(
    int(1280/12),
    int(360/2),
    bird_radius, 
    bird_radius
)
jump_force = 300

tube_speed = 200
tubes = []

def spawn_tube(tube_width = 75, gap_size = 200):
    height = random.randint(int(720 / 7), int(720 / 7 * 7))
    tubes.append(pygame.Rect(
        # Spawn x
        1280,
        # Spawn y
        0,
        # Width
        tube_width,
        # Height,
        height
    )) 
    tubes.append(pygame.Rect(
        # Spawn x
        1280,
        # Spawn y
        height + gap_size,
        # Width
        tube_width,
        # Height,
        720
    )) 

# Create custom spawn_tube event
spawn_timer = 2000
SPAWN_TUBE = pygame.event.custom_type()
pygame.time.set_timer(SPAWN_TUBE, spawn_timer)

dt = clock.tick(60) / 1000
while running:
    # Clear the screen
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == SPAWN_TUBE:
            spawn_tube()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_spd = -jump_force

    pygame.draw.rect(
        screen,
        "red",
        bird_rect
    )

    bird_spd += gravity * dt

    bird_rect.y += bird_spd * dt


    collide_1 = False
    collide_2 = False
    for i in range(0, len(tubes), 2):
        tubes[i].x -= tube_speed * dt
        tubes[i + 1].x -= tube_speed * dt
        pygame.draw.rect(
            screen, 
            "purple", 
            tubes[i]
        )
        pygame.draw.rect(
            screen, 
            "purple", 
            tubes[i + 1]
        )
    if tubes:
        if tubes[0].x < -tubes[0].width:
            tubes.pop(0)
        if tubes and tubes[0].x < -tubes[0].width:
            tubes.pop(0)
        collide_1 = pygame.Rect.colliderect(bird_rect, tubes[0])
        collide_2 = pygame.Rect.colliderect(bird_rect, tubes[1])

    if collide_1 or collide_2:
        print("Lost")

    
            

    pygame.display.flip()
    clock.tick(60) 

pygame.quit()
