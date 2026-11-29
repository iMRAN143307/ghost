import pygame
import asyncio
import os
import sys
import copy

pygame.mixer.pre_init(44100, -16, 2, 4096)
pygame.init()
screen = pygame.display.set_mode((1280, 720))
fpsClock = pygame.time.Clock()

RESET = pygame.USEREVENT + 1

def resource_path(relative_path):
    try:
        base_path = sys.MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

async def main():
    def load_and_scale(filename, size=None, transparency=None):
           if transparency is not None:
               unscaled = pygame.image.load(resource_path(f"{filename}.png")).convert()
           else:
               unscaled = pygame.image.load(resource_path(f"{filename}.png")).convert_alpha()
           if size is not None:
               return pygame.transform.scale(unscaled, size)
           else:
               return unscaled

    dpo = load_and_scale("dpo")
    po = load_and_scale("po")
    ghost = load_and_scale("ghost")

    playermode = "ghost"
    pcoords = [120, 600]
    buttondelay = 20
    level1 = {(120, 300, 238, 545, "dpo"), (500, 330, 560, 390, "switch1"), (650, 0, 675, 720, "gate1"), (500, 410, 560, 470, "rock"), (900, 50, 960, 150, "door")}
    level2 = {}
    level = level1
    current = copy.deepcopy(level1)

    running = True

    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == RESET:
                current = copy.deepcopy(level)
                pcoords = [120, 600]

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            pcoords[1] -= 1
        if keys[pygame.K_s]:
            pcoords[1] += 1
        if keys[pygame.K_a]:
            pcoords[0] -= 1
        if keys[pygame.K_d]:
            pcoords[0] += 1
        if keys[pygame.K_r]:
            pygame.event.post(pygame.event.Event(RESET))
        if keys[pygame.K_SPACE] and buttondelay == 0:
            for item in current:
                if item[4] == "dpo" and item[0] < pcoords[0] + 57 < item[2] and item[1] < pcoords[1] + 95 < item[3]:
                    pass
            buttondelay = 20
        if pcoords[0] > 1280:
            pcoords[0] = 1280
        elif pcoords[0] < 0:
            pcoords[0] = 0
        if pcoords[1] > 720:
            pcoords[1] = 720
        elif pcoords[1] < 0:
            pcoords[1] = 0
        screen.fill("black")
        screen.blit(ghost, pcoords)
        pygame.display.flip()
        await asyncio.sleep(0)

    pygame.mixer.music.stop()
    pygame.quit()

asyncio.run(main())
