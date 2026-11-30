import pygame
import asyncio
import os
import sys
import copy

pygame.mixer.pre_init(44100, -16, 2, 4096)
pygame.init()
screen = pygame.display.set_mode((1280, 720))

GW = 115
GH = 190
HW = 118
HH = 240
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
    pcoords = [120.0, 720 - GH]
    buttondelay = 20
    found = 0
    level1 = {(120, 300, 120 + HW, 300 + HH, "dpo"), (500, 330, 560, 390, "switch1"), (650, 0, 675, 720, "gate1"), (500, 410, 560, 470, "rock"), (900, 50, 960, 150, "door")}
    level2 = {}
    level = level1
    current = copy.deepcopy(level1)
    fpsClock = pygame.time.Clock()
    dt = 0

    running = True

    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == RESET:
                current = copy.deepcopy(level)
                pcoords = [120, 720 - GH]

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            pcoords[1] -= 500 * dt
        if keys[pygame.K_s]:
            pcoords[1] += 500 * dt
        if keys[pygame.K_a]:
            pcoords[0] -= 500 * dt
        if keys[pygame.K_d]:
            pcoords[0] += 500 * dt
        if keys[pygame.K_r]:
            pygame.event.post(pygame.event.Event(RESET))
        if keys[pygame.K_SPACE] and buttondelay == 0:
            found = 0
            for item in current:
                if item[4] == "dpo" and playermode == "ghost" and item[0] < pcoords[0] + (GW/2) < item[2] and item[1] < pcoords[1] + (GH/2) < item[3]:
                    playermode = "po"
                    found = 1
                    current.remove(item)
            if found == 0:
                playermode = "ghost"
                current.add((pcoords[0], pcoords[1], pcoords[0] + HW, pcoords[1] + HH, "dpo"))
            buttondelay = 20
        if pcoords[0] > 1280 - GW:
            pcoords[0] = 1280 - GW
        elif pcoords[0] < 0:
            pcoords[0] = 0
        if pcoords[1] > 720 - GH:
            pcoords[1] = 720 - GH
        elif pcoords[1] < 0:
            pcoords[1] = 0
        screen.fill("black")
        for item in current:
            pass #draw
        screen.blit(ghost, pcoords)
        pygame.display.flip()
        dt = fpsClock.tick(60) / 1000
        buttondelay = max(buttondelay - (100 * dt), 0)
        await asyncio.sleep(0)

    pygame.mixer.music.stop()
    pygame.quit()

asyncio.run(main())
