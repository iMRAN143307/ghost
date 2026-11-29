import pygame
import asyncio
import os
import sys

pygame.mixer.pre_init(44100, -16, 2, 4096)
pygame.init()
screen = pygame.display.set_mode((1280, 720))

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

    level = 1
    playermode = "ghost"
    pcoords = [120, 600]
    buttondelay = 20
    level1 = {(120, 300, 238, 545, "dpo"), (500, 330, 560, 390, "switch1"), (650, 0, 675, 720, "gate1")}

    running = True

    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            pcoords[1] -= 1
        if keys[pygame.K_s]:
            pcoords[1] += 1
        if keys[pygame.K_a]:
            pcoords[0] -= 1
        if keys[pygame.K_d]:
            pcoords[0] += 1

        screen.fill("black")
        screen.blit(ghost, pcoords)
        pygame.display.flip()
        await asyncio.sleep(0)

    pygame.mixer.music.stop()
    pygame.quit()

asyncio.run(main())
