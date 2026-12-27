
import cv2
import pygame
import sys

VIDEO_PATH = "eye.mp4"
MUSIC_PATH = "background.mp3"

COLS = 160
ASCII_CHARS = " .:-=+*#%@"

# Initialize pygame
pygame.init()
pygame.mixer.init()

# Background music
pygame.mixer.music.load(MUSIC_PATH)
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

font = pygame.font.SysFont("Courier New", 10, bold=True)

CELL_W = font.size("A")[0]
CELL_H = font.get_linesize()

cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    print("Cannot open video!")
    pygame.quit()
    sys.exit()

fps = cap.get(cv2.CAP_PROP_FPS)
if fps <= 0:
    fps = 30

ret, frame = cap.read()

if not ret:
    print("No video frames!")
    cap.release()
    pygame.quit()
    sys.exit()

h, w = frame.shape[:2]

ROWS = int(COLS * h / w * CELL_W / CELL_H)

screen = pygame.display.set_mode(
    (COLS * CELL_W, ROWS * CELL_H)
)

pygame.display.set_caption("Colorful ASCII Video")

clock = pygame.time.Clock()

max_index = len(ASCII_CHARS) - 1

running = True
muted = False

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            # M = Mute / Unmute
            if event.key == pygame.K_m:
                muted = not muted

                if muted:
                    pygame.mixer.music.set_volume(0)
                else:
                    pygame.mixer.music.set_volume(0.5)

    if not ret:
        break

    small = cv2.resize(
        frame,
        (COLS, ROWS),
        interpolation=cv2.INTER_AREA
    )

    rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)

    screen.fill((0, 0, 0))

    for y in range(ROWS):
        for x in range(COLS):

            brightness = gray[y, x]

            index = int(brightness / 255 * max_index)

            char = ASCII_CHARS[index]

            if char != " ":

                r, g, b = rgb[y, x]

                text = font.render(
                    char,
                    True,
                    (int(r), int(g), int(b))
                )

                screen.blit(
                    text,
                    (x * CELL_W, y * CELL_H)
                )

    pygame.display.flip()

    clock.tick(fps)

    ret, frame = cap.read()

# Cleanup
cap.release()
pygame.mixer.music.stop()
pygame.quit()
