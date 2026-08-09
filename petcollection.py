import pygame
import random
import sys

pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pet Food Collection Game")

# Load background image (make sure the file exists in your folder)
background = pygame.image.load("background.png")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))   

# Pet sprite
class Pet(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("pet.png")
        self.image = pygame.transform.scale(self.image, (80, 80))
        self.rect = self.image.get_rect(center=(WIDTH // 2, HEIGHT // 2))

    def update(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x -= 5
        if keys[pygame.K_RIGHT]:
            self.rect.x += 5
        if keys[pygame.K_UP]:
            self.rect.y -= 5
        if keys[pygame.K_DOWN]:
            self.rect.y += 5

        # Keep pet on screen
        self.rect.x = max(0, min(self.rect.x, WIDTH - self.rect.width))
        self.rect.y = max(0, min(self.rect.y, HEIGHT - self.rect.height))

# Food sprite
class Food(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("food.png")
        self.image = pygame.transform.scale(self.image, (40, 40))
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(50, WIDTH - 50)
        self.rect.y = random.randint(50, HEIGHT - 50)

# Sprite groups
pet = Pet()
pet_group = pygame.sprite.GroupSingle(pet)

food_group = pygame.sprite.Group()
for _ in range(6):
    food_group.add(Food())

# Font for completion message
font = pygame.font.SysFont("Arial", 48)

clock = pygame.time.Clock()

# Game loop
running = True
game_complete = False

while running:
    keys = pygame.key.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if not game_complete:
        pet.update(keys)

        # Collision detection
        collided_food = pygame.sprite.spritecollide(pet, food_group, True)

        # Check if all food is collected
        if len(food_group) == 0:
            game_complete = True

    # Draw background
    screen.blit(background, (0, 0))

    # Draw sprites
    pet_group.draw(screen)
    food_group.draw(screen)

    # Completion message
    if game_complete:
        text = font.render("All Food Collected!", True, (255, 255, 255))
        text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(text, text_rect)

    pygame.display.flip()
    clock.tick(60)
