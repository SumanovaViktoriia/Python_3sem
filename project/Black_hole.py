import pygame
import math
import random
import sys
import json
from pathlib import Path

# ─── Константы ───────────────────────────────────────────────
LOGICAL_W = 1100
LOGICAL_H = 700
MAX_ERR = 5
T = 0.0
FONT_CACHE = {}
RECORD_PATH = Path(__file__).with_name("black_hole_record.json")

# ─── Инициализация ───────────────────────────────────────────
pygame.display.init()
pygame.font.init()
pygame.key.set_repeat(0)

# ─── Утилиты ──────────────────────────────────────────────────
def clamp(x):
    return max(0.0, min(1.0, x))

def with_alpha(color, alpha):
    return (color[0], color[1], color[2], alpha)

def draw_text_with_bg(surface, font, text, size, pos, align="center",
                      color=(255, 255, 255), alpha_bg=210):
    """Рисует текст с полупрозрачной подложкой."""
    key = (font, size)
    if key not in FONT_CACHE:
        FONT_CACHE[key] = pygame.font.Font(font, size)
    f = FONT_CACHE[key]
    t = f.render(text, True, color)

    rect = t.get_rect()
    if align == "left":
        rect.midleft = pos
    elif align == "right":
        rect.midright = pos
    else:
        rect.center = pos

    # Подложка
    bg = pygame.Surface((rect.width + 20, rect.height + 10), pygame.SRCALPHA)
    bg.fill((10, 10, 20, alpha_bg))
    surface.blit(bg, (rect.x - 10, rect.y - 5))
    surface.blit(t, rect)

def draw_line(surface, a, b, thick, color):
    pygame.draw.line(surface, color, tuple(map(int, a)),
                     tuple(map(int, b)), max(1, int(thick)))

def draw_space(surface, alpha=255):
    surface.fill((5, 7, 22))
    for i in range(200):
        depth = 1 + i % 3
        x = (i * 83.4 + 17 - T * depth * 5) % LOGICAL_W
        y = (i * 47.1 + 39) % LOGICAL_H
        b = int(170 + 80 * math.sin(T * 2 + i))
        color = [(b, b, 255), (b, b, b), (b, int(b * .8), 180)][i % 3]
        pygame.draw.circle(surface, color, (int(x), int(y)), depth)

# ─── Рисование фигур ─────────────────────────────────────────
def draw_astronaut(surface, p, k=1.0, alpha=255):
    suit = with_alpha((230, 235, 245), alpha)
    edge = with_alpha((120, 130, 160), alpha)

    draw_line(surface, (p[0] - 18 * k, p[1] + 25 * k),
              (p[0] - 45 * k, p[1] + 55 * k), int(8 * k), suit)
    draw_line(surface, (p[0] + 18 * k, p[1] + 25 * k),
              (p[0] + 45 * k, p[1] + 55 * k), int(8 * k), suit)
    draw_line(surface, (p[0] - 12 * k, p[1] + 70 * k),
              (p[0] - 25 * k, p[1] + 115 * k), int(10 * k), suit)
    draw_line(surface, (p[0] + 12 * k, p[1] + 70 * k),
              (p[0] + 25 * k, p[1] + 115 * k), int(10 * k), suit)

    # Тело
    body = pygame.Rect(0, 0, int(52 * k), int(72 * k))
    body.center = (int(p[0]), int(p[1] + 40 * k))
    pygame.draw.rect(surface, suit, body)
    pygame.draw.rect(surface, edge, body, max(1, int(2 * k)))

    # Голова
    pygame.draw.circle(surface, suit, (int(p[0]), int(p[1] - 20 * k)), int(30 * k))
    pygame.draw.circle(surface, edge, (int(p[0]), int(p[1] - 20 * k)), int(30 * k), max(1, int(2 * k)))

    # Визор
    pygame.draw.circle(surface, with_alpha((80, 190, 235), alpha),
                       (int(p[0] + 6 * k), int(p[1] - 21 * k)), int(18 * k))

def draw_alien(surface, p, k=1.0, alpha=255):
    p = (p[0], p[1] + math.sin(T * 2 + p[0] * .01) * 5)
    skin = with_alpha((85, 230, 120), alpha)
    outline = with_alpha((20, 70, 40), alpha)

    pygame.draw.circle(surface, skin, (int(p[0]), int(p[1])), int(32 * k))
    pygame.draw.circle(surface, outline, (int(p[0]), int(p[1])), int(32 * k), max(1, int(2 * k)))

    for s in (-1, 1):
        ex = int(p[0] + 12 * s * k)
        ey = int(p[1] - 8 * k)
        if (T + p[0] * .01) % 4 < .15:
            draw_line(surface, (ex-8*k, ey), (ex+8*k, ey), 3*k, (0,0,0))
        else:
            pygame.draw.circle(surface, (0, 0, 0), (ex, ey), int(8 * k))
        draw_line(surface, (p[0] + 15 * s * k, p[1] - 26 * k),
                  (p[0] + 28 * s * k, p[1] - 52 * k), max(1, int(3 * k)), skin)

    body = pygame.Rect(0, 0, int(55 * k), int(70 * k))
    body.midtop = (int(p[0]), int(p[1] + 28 * k))
    pygame.draw.rect(surface, with_alpha((70, 75, 150), alpha), body)

def draw_rocket(surface, p, k=1.0):
    # Тело
    body = pygame.Rect(0, 0, int(50 * k), int(115 * k))
    body.center = (int(p[0]), int(p[1]))
    pygame.draw.rect(surface, (230, 235, 245), body)
    pygame.draw.rect(surface, (90, 100, 140), body, max(1, int(2 * k)))

    # Нос
    nose_pts = [
        (int(p[0]), int(p[1] - 92 * k)),
        (int(p[0] - 31 * k), int(p[1] - 45 * k)),
        (int(p[0] + 31 * k), int(p[1] - 45 * k)),
    ]
    pygame.draw.polygon(surface, (230, 65, 70), nose_pts)

    # Окно
    pygame.draw.circle(surface, (80, 190, 240),
                       (int(p[0]), int(p[1] - 20 * k)), int(14 * k))

    # Пламя
    fire_pts = [
        (int(p[0] - 18 * k), int(p[1] + 60 * k)),
        (int(p[0] + 18 * k), int(p[1] + 60 * k)),
        (int(p[0]), int(p[1] + (110 + 20 * math.sin(T * 12)) * k)),
    ]
    pygame.draw.polygon(surface, (255, 155, 35), fire_pts)

def draw_gallows(surface, errors):
    b = (350, 475)
    wood = (170, 115, 70)
    rope = (225, 195, 120)

    if errors > 0:
        draw_line(surface, (b[0] - 70, b[1]), (b[0] + 95, b[1]), 12, wood)
    if errors > 1:
        draw_line(surface, (b[0] - 25, b[1]), (b[0] - 25, b[1] - 210), 12, wood)
    if errors > 2:
        draw_line(surface, (b[0] - 25, b[1] - 210), (b[0] + 105, b[1] - 210), 12, wood)
    if errors > 3:
        draw_line(surface, (b[0] + 105, b[1] - 210), (b[0] + 105, b[1] - 150), 5, rope)
    if errors > 4:
        pygame.draw.circle(surface, rope, (int(b[0] + 105), int(b[1] - 130)), 22, 5)

def draw_black_hole(surface, c):
    cx, cy = map(int, c)
    glow = pygame.Surface((420, 420), pygame.SRCALPHA)
    for i in range(12):
        pygame.draw.circle(glow, (140, 40, 240, 40-i*3), (210,210), 80+i*6, 6)
    surface.blit(glow, (cx-210, cy-210))
    for i in range(8):
        r = 55 + i*18 + math.sin(T*3+i)*5
        rect = pygame.Rect(0,0,int(2*r),int(1.1*r))
        rect.center = (cx,cy)
        pygame.draw.ellipse(surface, (150,60,230), rect, 2)
    for i in range(100):
        r = 80 + i*17 % 110
        a = T*180/r + i*2.4
        x = cx + math.cos(a)*r
        y = cy + math.sin(a)*r*.55
        pygame.draw.circle(surface, (220,130,255), (int(x),int(y)), 1+i%3)
    pygame.draw.circle(surface, (0,0,0), (cx,cy), 75)
    pygame.draw.circle(surface, (220,160,255), (cx,cy), 75, 3)


def draw_fading_astronaut(surface, p, k, alpha):
    layer = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
    draw_astronaut(layer, p, k)
    layer.set_alpha(alpha)
    surface.blit(layer, (0,0))

def draw_table(surface):
    rect = pygame.Rect(420, 435, 600, 35)
    pygame.draw.rect(surface, (70, 48, 88), rect)
    pygame.draw.rect(surface, (170, 140, 230), rect, 3)

# ─── Логика ──────────────────────────────────────────────────
class Words:
    def __init__(self):
        self.groups = [
            {"ЛУНА":"Естественный спутник Земли", "МАРС":"Красная планета", "КОСМОС":"Пространство за пределами Земли", "РАКЕТА":"Аппарат для полёта в космос"},
            {"ПЛАНЕТА":"Небесное тело, обращающееся вокруг звезды", "ОРБИТА":"Траектория движения небесного тела", "КОМЕТА":"Ледяное тело, образующее хвост около Солнца", "ГАЛАКТИКА":"Огромная система звёзд", "МЕТЕОР":"Световое явление в атмосфере", "СПУТНИК":"Тело, обращающееся вокруг другого тела"},
            {"ТУМАННОСТЬ":"Облако газа и пыли", "ГРАВИТАЦИЯ":"Взаимное притяжение тел", "СИНГУЛЯРНОСТЬ":"Особая область в классической модели чёрной дыры", "МАГНИТОСФЕРА":"Область влияния магнитного поля планеты"}
        ]

    def get(self, difficulty=1):
        return random.choice(list(self.groups[difficulty]))

    def get_hint(self, word):
        return next((g[word] for g in self.groups if word in g), "")

class Logic:
    def __init__(self):
        self.max_errors = MAX_ERR
        self.word = ""
        self.good = set()
        self.bad = set()

    def reset(self, w):
        self.word = w
        self.good.clear()
        self.bad.clear()

    def guess(self, c):
        if c in self.good or c in self.bad:
            return False
        if c in self.word:
            self.good.add(c)
        else:
            self.bad.add(c)
        return True

    def is_guessed(self, c):
        return c in self.good or c in self.bad

    def err(self):
        return len(self.bad)

    def win(self):
        return all(c in self.good for c in self.word)

    def lose(self):
        return self.err() >= self.max_errors

    def any_good(self):
        return len(self.good) > 0

    def real(self):
        return self.word

    def show(self):
        return " ".join(c if c in self.good else "_" for c in self.word)

    def wrong(self):
        if not self.bad:
            return "-"
        return " ".join(sorted(self.bad))

# ─── Состояния ───────────────────────────────────────────────
INTRO, PLAY, WIN, LOSE, HOLE, MENU = range(6)

# ─── Игра ────────────────────────────────────────────────────
class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode(
            (int(LOGICAL_W * 0.85), int(LOGICAL_H * 0.85)),
            pygame.RESIZABLE
        )
        pygame.display.set_caption("Чёрная дыра")

        # Логический холст
        self.canvas = pygame.Surface((LOGICAL_W, LOGICAL_H))

        self.clock = pygame.time.Clock()
        self.words = Words()
        self.logic = Logic()
        self.state = MENU
        self.panel = 0
        self.end_time = 0.0
        self.difficulty = 1
        self.score = 0
        self.wins = 0
        self.losses = 0
        self.hint_used = False
        self.flash_time = -10
        self.flash_color = (0,0,0)
        self.record = 0
        try:
            self.record = max(0, int(json.loads(RECORD_PATH.read_text())["record"]))
        except (OSError, ValueError, KeyError, TypeError):
            pass

        # Шрифт
        self.font_path = self._find_font()
        if not self.font_path:
            print("[WARN] Font not loaded.")

        self.logic.reset(self.words.get())

    def _find_font(self):
        candidates = [
            "assets/DejaVuSans.ttf",
            "assets/arial.ttf",
            "C:/Windows/Fonts/arial.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
        for p in candidates:
            try:
                pygame.font.Font(p, 20)
                return p
            except Exception:
                continue
        return None

    def to_upper_ru(self, u):
        if 'а' <= u <= 'я':
            return chr(ord(u) - ord('а') + ord('А'))
        if u == 'ё':
            return 'Ё'
        if 'А' <= u <= 'Я':
            return u
        if u == 'Ё':
            return 'Ё'
        return None

    def restart(self):
        self.logic.reset(self.words.get(self.difficulty))
        self.logic.max_errors = (7, 5, 3)[self.difficulty]
        self.state = PLAY
        self.panel = 0
        self.hint_used = False
        self.flash_time = -10

    def save_record(self):
        if self.score > self.record:
            self.record = self.score
            try:
                RECORD_PATH.write_text(json.dumps({"record": self.record}), encoding="utf-8")
            except OSError:
                pass

    def check_result(self):
        if self.logic.win():
            self.state = WIN
            self.wins += 1
            self.score += 100 + 20*(self.logic.max_errors-self.logic.err())
        elif self.logic.lose():
            self.state = LOSE if self.logic.any_good() else HOLE
            self.losses += 1
        else:
            self.save_record()
            return
        self.end_time = pygame.time.get_ticks()/1000
        self.save_record()

    def handle_events(self):
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    if self.state == MENU:
                        pygame.quit()
                        sys.exit()
                    self.state = MENU
                    continue
                if self.state == MENU:
                    if e.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                        self.difficulty = e.key - pygame.K_1
                    elif e.key == pygame.K_SPACE:
                        self.state = INTRO
                        self.panel = 0
                    continue
                if e.key == pygame.K_SPACE and self.state != PLAY:
                    self.restart()
                    continue
                if self.state != PLAY:
                    continue
                if e.key == pygame.K_F1:
                    if not self.hint_used:
                        available = sorted(set(self.logic.word)-self.logic.good)
                        if available:
                            self.logic.good.add(random.choice(available))
                            self.hint_used = True
                            self.check_result()
                    continue
                c = self.to_upper_ru(e.unicode) if e.unicode else None
                if not c or self.logic.is_guessed(c):
                    continue
                self.logic.guess(c)
                self.flash_time = T
                if c in self.logic.good:
                    self.score += 10
                    self.flash_color = (30,220,100)
                else:
                    self.score = max(0,self.score-5)
                    self.flash_color = (230,30,50)
                self.check_result()
            if e.type == pygame.MOUSEBUTTONDOWN and self.state == INTRO:
                self.panel += 1
                if self.panel > 3:
                    self.restart()

    def draw_menu(self):
        draw_space(self.canvas)
        draw_black_hole(self.canvas, (550,240))
        for text, size, pos in [
            ("ЧЁРНАЯ ДЫРА", 58, (550,100)),
            ("ПРОБЕЛ — начать приключение", 30, (550,410)),
            ("1 — лёгкая   2 — средняя   3 — сложная", 26, (550,465)),
            ("Сложность: " + ("лёгкая", "средняя", "сложная")[self.difficulty], 26, (550,515)),
            (f"Рекорд: {self.record}   |   Очки: {self.score}", 24, (550,565)),
            ("ESC — выход", 22, (550,635))]:
            draw_text_with_bg(self.canvas,self.font_path,text,size,pos)

    def draw_flash(self):
        elapsed = T-self.flash_time
        if 0 <= elapsed < .25:
            layer = pygame.Surface((LOGICAL_W,LOGICAL_H),pygame.SRCALPHA)
            layer.fill((*self.flash_color,int(65*(1-elapsed/.25))))
            self.canvas.blit(layer,(0,0))


    # ─── Отрисовка сцен ──────────────────────────────────────
    def draw_intro(self):
        draw_space(self.canvas)

        frame = pygame.Rect(60, 70, 980, 520)
        pygame.draw.rect(self.canvas, (18, 22, 48), frame)
        pygame.draw.rect(self.canvas, (235, 235, 255), frame, 6)

        if self.panel == 0:
            draw_text_with_bg(self.canvas, self.font_path, "ЧЁРНАЯ ДЫРА", 54, (550, 125))
            draw_rocket(self.canvas, (310, 360), 1.2)
            draw_astronaut(self.canvas, (760, 390), 1.05)
            draw_text_with_bg(self.canvas, self.font_path,
                              "Одинокий космонавт летит через галактику.",
                              30, (550, 555))
        elif self.panel == 1:
            # НЛО
            ufo_rect = pygame.Rect(0, 0, 180, 80)
            ufo_rect.center = (560, 240)
            pygame.draw.ellipse(self.canvas, (120, 125, 180), ufo_rect)
            draw_rocket(self.canvas, (560, 440), 0.9)
            draw_alien(self.canvas, (380, 240), 0.8)
            draw_alien(self.canvas, (740, 240), 0.8)
            draw_text_with_bg(self.canvas, self.font_path,
                              "Инопланетяне захватывают корабль.",
                              30, (550, 555))
        elif self.panel == 2:
            draw_table(self.canvas)
            draw_astronaut(self.canvas, (255, 385), 0.9)
            draw_alien(self.canvas, (720, 340), 1.0)
            draw_alien(self.canvas, (870, 340), 1.0)
            draw_text_with_bg(self.canvas, self.font_path,
                              "Выбирай: игра или ужин!", 38, (550, 150))
            draw_text_with_bg(self.canvas, self.font_path,
                              "Угадай слово, иначе тебя сначала повесят, а потом съедят.",
                              25, (550, 555))
        else:
            draw_gallows(self.canvas, MAX_ERR)
            draw_black_hole(self.canvas, (800, 330))
            draw_text_with_bg(self.canvas, self.font_path,
                              f"Вводи русские буквы. Ошибок всего {(7,5,3)[self.difficulty]}.",
                              28, (550, 170))
            draw_text_with_bg(self.canvas, self.font_path,
                              "Победа — ракета улетает. Нет верных букв — чёрная дыра.",
                              27, (550, 225))

        draw_text_with_bg(self.canvas, self.font_path,
                          "Кликни, чтобы продолжить", 23, (550, 645))

    def draw_play(self):
        draw_space(self.canvas)
        draw_table(self.canvas)
        draw_astronaut(self.canvas, (230,385), .9)
        for x,y,k in [(720,340,.9),(850,330,1.05),(970,350,.85)]:
            draw_alien(self.canvas,(x,y),k)
        limit = self.logic.max_errors
        errors = self.logic.err()
        draw_gallows(self.canvas, 5*errors//limit)
        draw_text_with_bg(self.canvas,self.font_path,f"Ошибки: {self.logic.wrong()}",24,(60,30),"left")
        draw_text_with_bg(self.canvas,self.font_path,f"Энергия: {limit-errors}/{limit}",24,(60,65),"left")
        for i in range(limit):
            rect = pygame.Rect(60+i*45,90,36,18)
            pygame.draw.rect(self.canvas,(80,230,160) if i<limit-errors else (65,40,65),rect,border_radius=5)
        draw_text_with_bg(self.canvas,self.font_path,f"Очки: {self.score} | Рекорд: {self.record}",24,(1040,30),"right")
        draw_text_with_bg(self.canvas,self.font_path,self.words.get_hint(self.logic.word),24,(550,150))
        draw_text_with_bg(self.canvas,self.font_path,"Подсказка использована" if self.hint_used else "F1 — открыть букву",22,(550,195))
        n = len(self.logic.word)
        gap = 8
        w = min(58,(850-(n-1)*gap)//n)
        start = (LOGICAL_W-n*w-(n-1)*gap)//2
        for i,c in enumerate(self.logic.word):
            rect = pygame.Rect(start+i*(w+gap),590,w,60)
            good = c in self.logic.good
            pygame.draw.rect(self.canvas,(25,85,65) if good else (25,30,60),rect,border_radius=8)
            pygame.draw.rect(self.canvas,(80,230,160) if good else (140,150,220),rect,2,border_radius=8)
            draw_text_with_bg(self.canvas,self.font_path,c if good else "_",30,rect.center,alpha_bg=0)
        draw_text_with_bg(self.canvas,self.font_path,"ESC — меню",20,(550,675))

    def draw_ending(self):
        t = pygame.time.get_ticks() / 1000.0 - self.end_time
        draw_space(self.canvas)

        if self.state == WIN:
            if t < 6:
                draw_rocket(self.canvas,
                            (550 + math.sin(T * 2) * 45, 620 - t * 150), 1.2)
            draw_text_with_bg(self.canvas, self.font_path, "ПОБЕДА!",
                              54, (550, 105))
            draw_text_with_bg(self.canvas, self.font_path,
                              "Космонавт улетает домой.", 30, (550, 165))
        elif self.state == LOSE:
            draw_gallows(self.canvas, MAX_ERR)
            draw_astronaut(self.canvas,
                           (220 + min(t / 4, 1.0) * 500, 430), 0.9)
            draw_alien(self.canvas, (220, 420), 0.9)
            draw_alien(self.canvas, (890, 420), 1.0)
            draw_text_with_bg(self.canvas, self.font_path, "ПРОИГРЫШ",
                              50, (550, 105))
            draw_text_with_bg(self.canvas, self.font_path,
                              f"Слово было: {self.logic.real()}",
                              30, (550, 165))
        else:  # HOLE
            draw_black_hole(self.canvas, (610, 360))
            p = clamp(t / 5)
            q = p ** 2
            if p < 1:
                draw_fading_astronaut(self.canvas, (220+390*q,445-85*q),
                                      max(.15,.9*(1-p)), int(255*(1-p)))
            draw_alien(self.canvas, (150, 420), 0.9)
            draw_alien(self.canvas, (270, 410), 0.95)
            draw_text_with_bg(self.canvas, self.font_path,
                              "КОНЦОВКА: ЧЁРНАЯ ДЫРА", 43, (550, 100))
            draw_text_with_bg(self.canvas, self.font_path,
                              f"Не угадана ни одна буква. Слово: {self.logic.real()}",
                              28, (550, 165))

        draw_text_with_bg(self.canvas, self.font_path,
                          "Нажми ПРОБЕЛ для новой игры", 24, (550, 640))

    def draw(self):
        self.canvas.fill((0, 0, 0))

        if self.state == MENU:
            self.draw_menu()
        elif self.state == INTRO:
            self.draw_intro()
        elif self.state == PLAY:
            self.draw_play()
        else:
            self.draw_ending()

        self.draw_flash()

        # Масштабируем логический холст под окно
        win_w, win_h = self.screen.get_size()
        scale = min(win_w / LOGICAL_W, win_h / LOGICAL_H)
        new_w = max(1, int(LOGICAL_W * scale))
        new_h = max(1, int(LOGICAL_H * scale))
        scaled = pygame.transform.smoothscale(self.canvas, (new_w, new_h))

        self.screen.fill((0, 0, 0))
        self.screen.blit(scaled, ((win_w - new_w) // 2,
                                  (win_h - new_h) // 2))
        pygame.display.flip()

    def run(self):
        global T
        while True:
            dt = self.clock.tick(60) / 1000.0
            T += dt
            self.handle_events()
            self.draw()

# ─── Запуск ──────────────────────────────────────────────────
if __name__ == "__main__":
    Game().run()