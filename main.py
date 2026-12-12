import pygame
import asyncio
import os
import sys
import copy

pygame.mixer.pre_init(44100, -16, 2, 4096)
pygame.init()
screen = pygame.display.set_mode((1280, 720))

GW = 57.5
GH = 95.0
HW = 59
HH = 120
RESET = pygame.USEREVENT + 1
NEXT = pygame.USEREVENT + 2

def resource_path(relative_path):
    try:
        base_path = sys.MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

async def main():
    def load_and_scale(filename, size=None, transparency=None):
           if transparency is not None:
               unscaled = pygame.image.load(resource_path(f"{filename}.png")).convert_alpha()
           else:
               unscaled = pygame.image.load(resource_path(f"{filename}.png")).convert()
           if size is not None:
               return pygame.transform.scale(unscaled, size)
           else:
               return unscaled

    dpo = load_and_scale("dpo", (HW, HH), True)
    po = load_and_scale("po", (HW, HH), True)
    ghost = load_and_scale("ghost", (GW, GH), True)

    playermode = "ghost"
    switches_hit = set()
    pcoords = [120.0, 720.0 - GH]
    buttondelay = 20
    found = 0
    hnums = 1
    level1 = {(120, 300, 120 + HW, 300 + HH, "dpo"), (500, 330, 560, 390, "switch", 1), (650, 0, 675, 720, "gatedown", 1), (500, 410, 560, 470, "rock"), (900, 50, 1000, 200, "door")}
    level2 = {(120, 500, 120 + HW, 500 + HH, "dpo", 1), (720, 500, 720 + HW, 500 + HH, "dpo", 2), (610, 360, 670, 721, "wall"), (240, 500, 300, 560, "switch", 1), (840, 200, 900, 260, "rock"), (600, 50, 700, 200, "door"), (0, 350, 1280, 370, "gatedown", 1)}
    level3 = {(90, 550, 90 + HW, 550 + HH, "dpo"), (165, 300, 185, 720, "salt"), (640, 0, 660, 400, "salt"), (640, 400, 1280, 420, "salt"), (900, 240, 900 + HW, 240 + HH, "dpo"), (900, 50, 1000, 200, "door")}
    level4 = {(10, 260, 10 + HW, 260 + HH, "dpo"), (120, 530, 180, 590, "switch", 1), (90, 50, 190, 200, "door"), (220, 0, 240, 720, "gatedown", 2)}
    level = level1
    dpopos = {149.5}
    rpos = {(530, 440)}
    current = copy.deepcopy(level1)
    fpsClock = pygame.time.Clock()
    dt = 0

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == RESET:
                dpopos = set()
                rpos = set()
                hnums = 0
                for item in level:
                    if item[4] == "dpo":
                        hnums += 1
                        dpopos.add((item[0] + item[2])/2)
                    elif item[4] == "rock":
                        temprpo = (item[0] + 30, item[1] + 30)
                        rpos.add(temprpo)
                playermode = "ghost"
                current = copy.deepcopy(level)
                pcoords = [120.0, 720.0 - GH] #change to make level-dependent
                switches_hit = set()
            if event.type == NEXT:
                if level == level1:
                    level = level2
                    pygame.event.post(pygame.event.Event(RESET))
                elif level == level2:
                    level = level3
                    pygame.event.post(pygame.event.Event(RESET))
                elif level == level3:
                    level = level4
                    pygame.event.post(pygame.event.Event(RESET))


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
                    dpopos.remove((item[0] + item[2]) / 2)
                    break
            if found == 0 and playermode == "po":
                playermode = "ghost"
                current.add((pcoords[0], pcoords[1], pcoords[0] + HW, pcoords[1] + HH, "dpo"))
                dpopos.add((pcoords[0] + pcoords[0] + HW) / 2)
            buttondelay = 20
        if pcoords[0] > 1280 - GW and playermode == "ghost":
            pcoords[0] = 1280 - GW
        elif pcoords[0] > 1280 - HW and playermode == "po":
            pcoords[0] = 1280 - HW
        elif pcoords[0] < 0:
            pcoords[0] = 0
        if pcoords[1] > 720 - GH and playermode == "ghost":
            pcoords[1] = 720 - GH
        elif pcoords[1] > 720 - HH and playermode == "po":
            pcoords[1] = 720 - HH
        elif pcoords[1] < 0:
            pcoords[1] = 0
        screen.fill((165, 80, 245))
        for item in current:
            if item[4] == "switch":
                bucket = 0
                pygame.draw.rect(screen, "blue", pygame.Rect(item[0], item[1], item[2] - item[0], item[3] - item[1]))
                if playermode == "po" and item[0] < pcoords[0] + (HW/2) < item[2] and item[1] < pcoords[1] + HH < item[3]:
                    bucket = 1
                for dpopo in dpopos:
                    if item[0] < dpopo < item[2]:
                        bucket = 1
                for rpo in rpos:
                    if item[0] - 30 < rpo[0] < item[2] + 30 and item[1] - 30 < rpo[1] < item[3] + 30:
                        bucket = 1
                if bucket == 1:
                    switches_hit.add(item[5])
                if item[5] in switches_hit and bucket == 0:
                    switches_hit.remove(item[5])
            elif item[4] == "gateup":
                if item[5] not in switches_hit:
                    current.add((item[0], item[1], item[2], item[3], "gatedown", item[5]))
                    current.remove(item)
            elif item[4] == "gatedown":
                pygame.draw.rect(screen, "pink", pygame.Rect(item[0], item[1], item[2] - item[0], item[3] - item[1]))
                if item[5] in switches_hit:
                    current.add((item[0], item[1], item[2], item[3], "gateup", item[5]))
                    current.remove(item)
                if pcoords[0] < item[0] < pcoords[0] + HW and playermode == "po":
                    pcoords[0] = item[0] - HW
                elif pcoords[0] < item[2] < pcoords[0] + HW and playermode == "po":
                    pcoords[0] = item[0] + 1000
                elif pcoords[1] < item[1] < pcoords[1] + HW and playermode == "po":
                    pcoords[1] = item[1]
                elif pcoords[1] < item[3] < pcoords[1] + HW and playermode == "po":
                    pcoords[1] = item[1] + HW
            elif item[4] == "wall":
                pygame.draw.rect(screen, "red", pygame.Rect(item[0], item[1], item[2] - item[0], item[3] - item[1]))
                if pcoords[0] < item[0] < pcoords[0] + HW and pcoords[1] + HH > item[1] and playermode == "po":
                    pcoords[0] = item[0] - HW
                elif pcoords[0] < item[2] < pcoords[0] + HW and pcoords[1] + HH > item[1] and playermode == "po":
                    pcoords[0] += 500 * dt
            elif item[4] == "door":
                pygame.draw.rect(screen, "black", pygame.Rect(item[0], item[1], item[2] - item[0], item[3] - item[1]))
                pygame.draw.ellipse(screen, "black", pygame.Rect(item[0], item[1] - 46, item[2] - item[0], item[3] - item[1] - 46))
                if playermode == "po" and item[0] < pcoords[0] + HW < item[2] and item[1] < pcoords[1] + HH < item[3]:
                    playermode = "ghost"
                    hnums -= 1
                    if hnums == 0:
                        pygame.event.post(pygame.event.Event(NEXT))
            elif item[4] == "salt":
                pygame.draw.rect(screen, "cyan", pygame.Rect(item[0], item[1], item[2] - item[0], item[3] - item[1]))
                if pcoords[0] < item[0] < pcoords[0] + GW and pcoords[1] + GH > item[1] and pcoords[1] < item[3] and playermode == "ghost":
                    pcoords[0] = item[0] - GW
                elif pcoords[0] < item[2] < pcoords[0] + GW and pcoords[1] + GH > item[1] and pcoords[1] < item[3] and playermode == "ghost":
                    pcoords[0] += 500 * dt
                elif pcoords[1] < item[1] < pcoords[1] + GW and pcoords[0] + GW > item[3] and playermode == "ghost":
                    pcoords[1] = item[1]
                elif pcoords[1] < item[3] < pcoords[1] + GW and pcoords[0] + GW > item[3] and playermode == "ghost":
                    pcoords[1] = item[1] + GW
        for item in current:
            if item[4] == "rock":
                if pcoords[0] < item[0] < pcoords[0] + HW and playermode == "po" and item[1] < pcoords[1] + (0.5*HH) < item[3]:
                    current.remove(item)
                    rpos.remove((item[0] + 30, item[1] + 30))
                    item = (item[0] + 500*dt, item[1], item[2] + 500*dt, item[3], item[4])
                    rpos.add((item[0] + 30, item[1] + 30))
                    current.add(item)
                if pcoords[0] < item[2] < pcoords[0] + HW and playermode == "po" and item[1] < pcoords[1] + (0.5*HH) < item[3]:
                    current.remove(item)
                    rpos.remove((item[0] + 30, item[1] + 30))
                    item = (item[0] - 500*dt, item[1], item[2] - 500*dt, item[3], item[4])
                    rpos.add((item[0] + 30, item[1] + 30))
                    current.add(item)
                if pcoords[1] < item[1] < pcoords[1] + HH and playermode == "po" and item[0] < pcoords[0] + (0.5*HW) < item[2]:
                    current.remove(item)
                    rpos.remove((item[0] + 30, item[1] + 30))
                    item = (item[0], item[1] + 500*dt, item[2], item[3] + 500*dt, item[4])
                    rpos.add((item[0] + 30, item[1] + 30))
                    current.add(item)
                if pcoords[1] < item[3] < pcoords[1] + HH and playermode == "po" and item[0] < pcoords[0] + (0.5*HW) < item[2]:
                    current.remove(item)
                    rpos.remove((item[0] + 30, item[1] + 30))
                    item = (item[0], item[1] - 500*dt, item[2], item[3] - 500*dt, item[4])
                    rpos.add((item[0] + 30, item[1] + 30))
                    current.add(item)
                pygame.draw.rect(screen, "grey", pygame.Rect(item[0], item[1], item[2] - item[0], item[3] - item[1]))
            if item[4] == "dpo":
                screen.blit(dpo, (item[0], item[1]))
        if playermode == "ghost":
            screen.blit(ghost, pcoords)
        else:
            screen.blit(po, pcoords)
        pygame.display.flip()
        dt = fpsClock.tick(60) / 1000
        buttondelay = max(buttondelay - (100 * dt), 0)
        await asyncio.sleep(0)

    pygame.mixer.music.stop()
    pygame.quit()

asyncio.run(main())
