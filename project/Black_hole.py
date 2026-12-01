import pygame
import math
import random
import sys

# ─── Константы ───────────────────────────────────────────────
LOGICAL_W = 1100
LOGICAL_H = 700
MAX_ERR = 5
T = 0.0

# ─── Инициализация ───────────────────────────────────────────
pygame.init()
pygame.key.set_repeat(0)

# ─── Утилиты ──────────────────────────────────────────────────
def clamp(x):
    return max(0.0, min(1.0, x))

def with_alpha(color, alpha):
    return (color[0], color[1], color[2], alpha)

def draw_text_with_bg(surface, font, text, size, pos, align="center",
                      color=(255, 255, 255), alpha_bg=210):
    """Рисует текст с полупрозрачной подложкой."""
    f = pygame.font.Font(font, size)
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
    dx = b[0] - a[0]
    dy = b[1] - a[1]
    length = math.hypot(dx, dy)
    if length == 0:
        return
    angle = math.degrees(math.atan2(dy, dx))

    # Создаём прямоугольник как «линию»
    line_surf = pygame.Surface((length, thick), pygame.SRCALPHA)
    line_surf.fill(color)
    rotated = pygame.transform.rotate(line_surf, -angle)
    rotated_rect = rotated.get_rect(center=(a[0] + dx / 2, a[1] + dy / 2))
    surface.blit(rotated, rotated_rect)

def draw_space(surface, alpha=255):
    """Фон — космос со звёздами."""
    surface.fill(with_alpha((5, 7, 22), alpha))
    for i in range(130):
        x = (i * 83.4 + 17) % LOGICAL_W
        y = (i * 47.1 + 39 + math.sin(T + i) * 3) % LOGICAL_H
        r = 1 + i % 3
        pygame.draw.circle(surface, with_alpha((180, 190, 255), alpha),
                           (int(x), int(y)), r)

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
    skin = with_alpha((85, 230, 120), alpha)
    outline = with_alpha((20, 70, 40), alpha)

    pygame.draw.circle(surface, skin, (int(p[0]), int(p[1])), int(32 * k))
    pygame.draw.circle(surface, outline, (int(p[0]), int(p[1])), int(32 * k), max(1, int(2 * k)))

    for s in (-1, 1):
        ex = int(p[0] + 12 * s * k)
        ey = int(p[1] - 8 * k)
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
    for i in range(8):
        radius = 55 + i * 18
        # Эллипс (сплюснутый круг)
        rect = pygame.Rect(0, 0, radius * 2, int(radius * 2 * 0.55))
        rect.center = (int(c[0]), int(c[1]))
        pygame.draw.ellipse(surface, with_alpha((150, 60, 230), 170), rect, 3)

    # Ядро
    pygame.draw.circle(surface, (0, 0, 0), (int(c[0]), int(c[1])), 75)
    pygame.draw.circle(surface, (220, 160, 255), (int(c[0]), int(c[1])), 75, 4)

def draw_table(surface):
    rect = pygame.Rect(420, 435, 600, 35)
    pygame.draw.rect(surface, (70, 48, 88), rect)
    pygame.draw.rect(surface, (170, 140, 230), rect, 3)

# ─── Логика ──────────────────────────────────────────────────
class Words:
    def __init__(self):
        self.words = [
            "КОСМОС", "РАКЕТА", "ПЛАНЕТА", "ОРБИТА", "КОМЕТА",
            "ГАЛАКТИКА", "МЕТЕОР", "СПУТНИК", "ТУМАННОСТЬ", "ГРАВИТАЦИЯ"
        ]

    def get(self):
        return random.choice(self.words)

class Logic:
    def __init__(self):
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
        return self.err() >= MAX_ERR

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
INTRO, PLAY, WIN, LOSE, HOLE = 0, 1, 2, 3, 4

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
        self.state = INTRO
        self.panel = 0
        self.end_time = 0.0
        self.input_blocked = False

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
        self.logic.reset(self.words.get())
        self.state = PLAY
        self.panel = 0
        self.end_time = pygame.time.get_ticks() / 1000.0
        self.input_blocked = True

    def handle_events(self):
        global T
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

                if e.key == pygame.K_SPACE:
                    if self.state != PLAY:
                        self.restart()
                    continue

                if self.state == PLAY:
                    if self.input_blocked:
                        self.input_blocked = False
                        continue
                    c = self.to_upper_ru(e.unicode) if e.unicode else None
                    if not c:
                        continue
                    if self.logic.is_guessed(c):
                        continue
                    self.logic.guess(c)
                    if self.logic.win():
                        self.state = WIN
                        self.end_time = pygame.time.get_ticks() / 1000.0
                    elif self.logic.lose():
                        self.state = LOSE if self.logic.any_good() else HOLE
                        self.end_time = pygame.time.get_ticks() / 1000.0

            if e.type == pygame.MOUSEBUTTONDOWN:
                if self.state == INTRO:
                    self.panel += 1
                    if self.panel > 3:
                        self.restart()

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
                              "Правила: вводи русские буквы. Ошибок всего 5.",
                              28, (550, 170))
            draw_text_with_bg(self.canvas, self.font_path,
                              "Победа — ракета улетает. Нет верных букв — чёрная дыра.",
                              27, (550, 225))

        draw_text_with_bg(self.canvas, self.font_path,
                          "Кликни, чтобы продолжить", 23, (550, 645))

    def draw_play(self):
        draw_space(self.canvas)
        draw_table(self.canvas)
        draw_astronaut(self.canvas, (230, 385), 0.9)
        draw_alien(self.canvas, (720, 340), 0.9)
        draw_alien(self.canvas, (850, 330), 1.05)
        draw_alien(self.canvas, (970, 350), 0.85)
        draw_gallows(self.canvas, self.logic.err())

        panel = pygame.Rect(125, 575, 850, 85)
        pygame.draw.rect(self.canvas, (15, 20, 40), panel)
        pygame.draw.rect(self.canvas, (160, 190, 255), panel, 4)

        draw_text_with_bg(self.canvas, self.font_path, self.logic.show(),
                          42, (550, 620))
        draw_text_with_bg(self.canvas, self.font_path,
                          f"Ошибки: {self.logic.wrong()}", 24, (60, 30), "left")
        draw_text_with_bg(self.canvas, self.font_path,
                          f"Попытки: {self.logic.err()} / 5", 24, (60, 64), "left")
        draw_text_with_bg(self.canvas, self.font_path,
                          "ПРОБЕЛ — новая игра после завершения.",
                          22, (1040, 30), "right")

    def draw_ending(self):
        t = pygame.time.get_ticks() / 1000.0 - self.end_time
        draw_space(self.canvas)

        if self.state == WIN:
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
            draw_astronaut(self.canvas,
                           (220 + p * 390, 445 - p * 90), 0.9 - 0.75 * p)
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

        if self.state == INTRO:
            self.draw_intro()
        elif self.state == PLAY:
            self.draw_play()
        else:
            self.draw_ending()

        # Масштабируем логический холст под окно
        win_w, win_h = self.screen.get_size()
        scale = min(win_w / LOGICAL_W, win_h / LOGICAL_H)
        new_w = int(LOGICAL_W * scale)
        new_h = int(LOGICAL_H * scale)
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