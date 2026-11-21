import pygame
import asyncio
import os
import sys

pygame.mixer.pre_init(44100, -16, 2, 4096)
pygame.init()
screen = pygame.display.set_mode((1440, 960))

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
    running = True

    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.flip()
        await asyncio.sleep(0)

    pygame.mixer.music.stop()
    pygame.quit()

asyncio.run(main())
