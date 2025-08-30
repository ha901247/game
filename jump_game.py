
import pygame
import speech_recognition as sr

# Initialize pygame
pygame.init()
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Whisper Quest")

# Colors
WHITE, RED, GREEN, BLUE = (255,255,255), (255,0,0), (0,255,0), (0,0,255)

# Hero
hero = pygame.Rect(250, 300, 50, 50)

# Speech recognizer
recognizer = sr.Recognizer()
mic = sr.Microphone()

def listen_command():
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio).lower()
        print("You said:", command)
        return command
    except:
        return ""

running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    command = listen_command()

    if "left" in command:
        hero.x -= 20
    elif "right" in command:
        hero.x += 20
    elif "jump" in command:
        hero.y -= 50
    elif "attack" in command:
        pygame.draw.circle(screen, RED, (hero.x+25, hero.y), 20)
    elif "shield" in command:
        pygame.draw.rect(screen, BLUE, (hero.x-10, hero.y-10, 70, 70), 2)

    pygame.draw.rect(screen, GREEN, hero)
    pygame.display.flip()
