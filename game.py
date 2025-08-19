import pygame
import random
import sys

# ---------------- VARIABLES (easy to edit) ----------------
WIDTH = 800
HEIGHT = 600
WINDOWED_SIZE = (WIDTH, HEIGHT)  # Keep original window size
FPS = 60
BIRD_COLOR = (255, 255, 0)
BIRD_RADIUS = 20
BIRD_GRAVITY = 0.3
FLAP_STRENGTH = -7
PIPE_WIDTH = 80
PIPE_GAP = 200
PIPE_SPEED = 4
BG_COLOR = (135, 206, 250)
FONT_COLOR = (255, 255, 255)

# ---------------- INITIALIZE PYGAME ----------------
# ---------------- INITIALIZE PYGAME ----------------
pygame.init()
pygame.display.set_caption("Flappy Bird In Python")
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 50)

# ---------------- GAME VARIABLES ----------------
bird_y = HEIGHT // 2
bird_vel = 0
pipes = []
score = 0
game_active = False
paused = False
admin_mode = False
fullscreen = True

# ---------------- FUNCTIONS ----------------
def draw_bird():
    pygame.draw.circle(screen, BIRD_COLOR, (WIDTH // 4, int(bird_y)), BIRD_RADIUS)

def draw_pipes():
    for top, bottom in pipes:
        pygame.draw.rect(screen, (34,139,34), top)
        pygame.draw.rect(screen, (34,139,34), bottom)

def check_collision():
    global game_active
    for top, bottom in pipes:
        if top.colliderect(WIDTH//4 - BIRD_RADIUS, bird_y - BIRD_RADIUS, BIRD_RADIUS*2, BIRD_RADIUS*2) \
        or bottom.colliderect(WIDTH//4 - BIRD_RADIUS, bird_y - BIRD_RADIUS, BIRD_RADIUS*2, BIRD_RADIUS*2):
            game_active = False
    if bird_y - BIRD_RADIUS <= 0 or bird_y + BIRD_RADIUS >= HEIGHT:
        game_active = False

def reset_game():
    global bird_y, bird_vel, pipes, score, game_active
    bird_y = HEIGHT // 2
    bird_vel = 0
    pipes = []
    add_pipe()
    score = 0
    game_active = True

def add_pipe():
    pipe_x = WIDTH + 100
    pipe_height = random.randint(100, HEIGHT - 100 - PIPE_GAP)
    top_pipe = pygame.Rect(pipe_x, 0, PIPE_WIDTH, pipe_height)
    bottom_pipe = pygame.Rect(pipe_x, pipe_height + PIPE_GAP, PIPE_WIDTH, HEIGHT - pipe_height - PIPE_GAP)
    pipes.append([top_pipe, bottom_pipe])

def draw_start_screen():
    screen.fill(BG_COLOR)
    title_text = font.render("Press any key or click to start", True, FONT_COLOR)
    screen.blit(title_text, (WIDTH//2 - title_text.get_width()//2, HEIGHT//2 - 50))
    pygame.display.update()

def draw_end_screen():
    screen.fill(BG_COLOR)
    title_text = font.render("Game Over", True, FONT_COLOR)
    score_text = font.render(f"Score: {score}", True, FONT_COLOR)
    restart_text = font.render("Press any key to restart", True, FONT_COLOR)

    screen.blit(title_text, (WIDTH//2 - title_text.get_width()//2, HEIGHT//2 - 100))
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2 - 40))
    screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 20))
    pygame.display.update()

def draw_pause_menu():
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(180)
    overlay.fill((0,0,0))
    screen.blit(overlay, (0,0))

    menu_text = [
        "PAUSED",
        "Press ESC or click Pause to Resume",
        "Press F to Toggle Fullscreen",
        "Press R to Reset Score",
        "Press Q to Quit"
    ]
    for i, line in enumerate(menu_text):
        t = font.render(line, True, FONT_COLOR)
        screen.blit(t, (WIDTH//2 - t.get_width()//2, HEIGHT//2 - 100 + i*50))

def draw_admin_panel():
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(200)
    overlay.fill((0,0,0))
    screen.blit(overlay, (0,0))
    admin_text = [
        "You found admin panel.",
        f"BIRD_GRAVITY: {BIRD_GRAVITY}",
        f"FLAP_STRENGTH: {FLAP_STRENGTH}",
        f"PIPE_SPEED: {PIPE_SPEED}",
        f"PIPE_GAP: {PIPE_GAP}",
        "Use number keys 1-5 to change variables",
        "Press H to exit admin panel"
    ]
    for i, line in enumerate(admin_text):
        t = font.render(line, True, FONT_COLOR)
        screen.blit(t, (WIDTH//2 - t.get_width()//2, HEIGHT//2 - 150 + i*50))

# ---------------- MAIN LOOP ----------------
running = True
while running:
    screen.fill(BG_COLOR)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if game_active:
                    paused = not paused
            if event.key == pygame.K_h:
                admin_mode = not admin_mode
            if admin_mode:
                # Simple admin adjustments
                if event.key == pygame.K_1:
                    BIRD_GRAVITY += 0.1
                if event.key == pygame.K_2:
                    BIRD_GRAVITY -= 0.1
                if event.key == pygame.K_3:
                    PIPE_SPEED += 1
                if event.key == pygame.K_4:
                    PIPE_SPEED -= 1
                if event.key == pygame.K_5:
                    PIPE_GAP += 10
                if event.key == pygame.K_6:
                    PIPE_GAP -= 10
            if event.key == pygame.K_f:
                fullscreen = not fullscreen
                if fullscreen:
                    screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
                    WIDTH, HEIGHT = screen.get_size()
                else:
                    screen = pygame.display.set_mode(WINDOWED_SIZE)
                    WIDTH, HEIGHT = WINDOWED_SIZE
            if event.key == pygame.K_r:
                score = 0
            if event.key == pygame.K_q:
                running = False
            if event.key in [pygame.K_SPACE, pygame.K_UP]:
                if not paused and not admin_mode:
                    bird_vel = FLAP_STRENGTH
            if not game_active and not admin_mode and not paused:
                reset_game()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if not paused and not admin_mode:
                if not game_active:
                    reset_game()
                bird_vel = FLAP_STRENGTH

    if admin_mode:
        draw_admin_panel()
    elif paused:
        draw_pause_menu()
    elif game_active:
        # Bird movement
        bird_vel += BIRD_GRAVITY
        bird_y += bird_vel
        draw_bird()

        # Pipe movement
        for pipe in pipes:
            pipe[0].x -= PIPE_SPEED
            pipe[1].x -= PIPE_SPEED

        # Remove pipes off-screen
        if pipes and pipes[0][0].x + PIPE_WIDTH < 0:
            pipes.pop(0)
            score += 1

        # Add new pipes
        if not pipes or pipes[-1][0].x < WIDTH - 300:
            add_pipe()

        draw_pipes()
        check_collision()

        # Draw score
        score_text = font.render(f"Score: {score}", True, FONT_COLOR)
        screen.blit(score_text, (10, 10))
    else:
        if score > 0:
            draw_end_screen()
        else:
            draw_start_screen()

    pygame.display.update()
    clock.tick(FPS)
