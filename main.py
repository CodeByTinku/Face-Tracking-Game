import cv2
import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Game Constants
WIDTH = 800
HEIGHT = 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

# Screen setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Face Tracking Arcade Game")
clock = pygame.time.Clock()

# Player setup
player_width = 80
player_height = 20
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - 50

# Obstacles
obstacle_width = 50
obstacle_height = 50
obstacle_speed = 5
obstacles = []

def spawn_obstacle():
    x = random.randint(0, WIDTH - obstacle_width)
    y = -obstacle_height
    obstacles.append(pygame.Rect(x, y, obstacle_width, obstacle_height))

# OpenCV Face Detection using Haar cascade
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# OpenCV Webcam
cap = cv2.VideoCapture(0)

score = 0
font = pygame.font.SysFont(None, 36)

spawn_timer = 0
running = True
game_over = False

while running:
    # --- Event handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    if game_over:
        screen.fill(BLACK)
        game_over_text = font.render(f"Game Over! Score: {score}", True, RED)
        restart_text = font.render("Press SPACE to Restart", True, WHITE)
        screen.blit(game_over_text, (WIDTH//2 - 120, HEIGHT//2 - 20))
        screen.blit(restart_text, (WIDTH//2 - 140, HEIGHT//2 + 30))
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game_over = False
                    score = 0
                    obstacles.clear()
        continue

    # --- OpenCV Face Tracking ---
    ret, frame = cap.read()
    if not ret:
        continue
        
    frame = cv2.flip(frame, 1) # Mirror image
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Detect faces
    faces = face_cascade.detectMultiScale(gray_frame, 1.3, 5)
    
    target_x = player_x
    if len(faces) > 0:
        (x, y, w, h) = faces[0]
        # Calculate center of face
        cx_cam = x + w / 2
        
        # Map center of face to screen width
        cam_height, cam_width, _ = frame.shape
        cx = int((cx_cam / cam_width) * WIDTH)
        
        target_x = cx - player_width // 2
        
        # Draw green rectangle around face
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    # Smooth the player movement
    player_x += (target_x - player_x) * 0.2
    
    if player_x < 0:
        player_x = 0
    if player_x > WIDTH - player_width:
        player_x = WIDTH - player_width
        
    player_rect = pygame.Rect(player_x, player_y, player_width, player_height)

    # Convert debug frame for mini display
    frame_small = cv2.resize(frame, (160, 120))
    frame_small = cv2.cvtColor(frame_small, cv2.COLOR_BGR2RGB)
    
    # Needs transposition because pygame expects (width, height, channels)
    frame_small = cv2.transpose(frame_small)
    frame_surface = pygame.surfarray.make_surface(frame_small)

    # --- Game Logic ---
    spawn_timer += 1
    # increase difficulty as score goes up
    if spawn_timer >= max(10, 60 - int(score * 1.5)): 
        spawn_obstacle()
        spawn_timer = 0
        
    for obs in obstacles[:]:
        obs.y += obstacle_speed + (score // 15)
        if obs.y > HEIGHT:
            obstacles.remove(obs)
            score += 1
        if player_rect.colliderect(obs):
            game_over = True
            break
            
    # --- Drawing ---
    screen.fill(BLACK)
    
    # Draw Player
    pygame.draw.rect(screen, BLUE, player_rect)
    
    # Draw Obstacles
    for obs in obstacles:
        pygame.draw.rect(screen, RED, obs)
        
    # Draw webcam feed inside the pygame window
    screen.blit(frame_surface, (WIDTH - 160, 0))
    
    # Draw Score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)

cap.release()
pygame.quit()
sys.exit()
