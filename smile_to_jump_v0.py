import cv2
import pygame
import random
import sys


face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades +
'haarcascade_frontalface_default.xml')
smile_cascade=cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open webcam.")
    sys.exit()

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)

pygame.init()
WIDTH, HEIGHT =700, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
font=pygame.font.SysFont("monospace",20, bold= True)
big_font=pygame.font.SysFont("sans-serif", 32, bold= True)


#variables
GROUND_Y=240
dino_x=50
dino_y=GROUND_Y-40
dino_w, dino_h =35,40
velocity_y=0
gravity=1.0
jump_force=-15
is_grounded=True


obstacles=[]
obstacle_timer=0
game_speed=6
score=0
game_over=False

def detect_smile(frame):
    """Detects if a smile is present in the frame using OpenCV."""
    gray=cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces=face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    for (x,y,w,h) in faces:
        roi_gray=gray[y:y+h, x:x+w]
        #restricting smile detection to lower hafl of the face
        roi_gray_mouth = roi_gray[int(h*0.55):,:]

        #smile detection
        smiles=smile_cascade.detectMultiScale(roi_gray_mouth, scaleFactor=1.7, minNeighbors=22)
        if len(smiles)>0:
            return True, (x,y,w,h)
        return False, (x,y,w,h)
    
    return False, None

def reset_game():
    global dino_y, velocity_y, is_grounded, obstacles, score, game_speed, game_over
    dino_y = GROUND_Y - dino_h
    velocity_y=0
    is_grounded=True
    obstacles.clear()
    score=0
    game_speed=6
    game_over=False


running =True
prev_smiling=False

while running:
    clock.tick(30)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if game_over:
                    reset_game()
                elif is_grounded:
                    velocity_y=jump_force
                    is_grounded=False

    ret, frame = cap.read()
    smiling=False
    face_box=None

    if ret:
        frame=cv2.flip(frame, 1)
        smiling, face_box= detect_smile(frame)

        if smiling and not prev_smiling:
            if game_over:
                reset_game()
            elif is_grounded:
                velocity_y=jump_force
                is_grounded=False
        prev_smiling=smiling

    if not game_over:
        score+=1
        if score%300 == 0 :
            game_speed += 0.5

        #dino gravity
        velocity_y+=gravity
        dino_y+=velocity_y
        if dino_y > GROUND_Y - dino_h:
            dino_y = GROUND_Y- dino_h
            velocity_y=0
            is_grounded=True

        #spawn obst
        obstacle_timer += 1
        if obstacle_timer > random.randint(45, 75):
            obs_h = random.choice([35, 45])
            obstacles.append(pygame.Rect(WIDTH, GROUND_Y - obs_h, 20, obs_h))
            obstacle_timer = 0

        #new obstacles and collision check
        dino_rect = pygame.Rect(dino_x, dino_y, dino_w, dino_h)
        for obs in  obstacles[:]:
            obs.x -= int(game_speed)
            if dino_rect.colliderect(obs):
                game_over = True
            if obs.right < 0:
                obstacles.remove(obs)

    screen.fill((250, 250, 250)) #render everything on screen

    pygame.draw.rect(screen, (70,70,70), (dino_x, dino_y, dino_w, dino_h))
    pygame.draw.rect(screen, (255, 255, 255), (dino_x+22, dino_y+6,5,5)) #eye

    for obs in obstacles:
        pygame.draw.rect(screen, (34, 139, 34), obs)

    score_text = font.render(f"SCORE: {score // 5}", True, (50, 50, 50))
    screen.blit(score_text, (20, 20))

    status_color = (0, 180, 0) if smiling else (200, 0, 0)
    status_label = "SMILE DETECTED :D" if smiling else "NEUTRAL :|"
    status_text = font.render(f"FACE: {status_label}", True, status_color)
    screen.blit(status_text, ( WIDTH - 280, 20 ))

    if game_over:
        over_text = big_font.render("GAME OVER", True, (200, 40, 40))
        sub_text = font.render("Smile to Restart",True, (100, 100, 100))
        screen.blit(over_text, (WIDTH//2 - 100, HEIGHT//2 -30))
        screen.blit(sub_text, (WIDTH // 2 - 85, HEIGHT // 2 + 15 ))

    pygame.display.flip()


    if ret:
        if face_box:
            fx, fy, fw, fh = face_box
            cv2.rectangle( frame, (fx, fy), (fx+fw, fy+fh), (0, 255, 0) if smiling else (0,0,0),2)
            cv2.imshow("Webcam Feed (Press Q to quit)", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

cap.release()
cv2.destroyAllWindows()
pygame.quit()




