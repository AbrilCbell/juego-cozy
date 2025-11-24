# scenes/scene_trees.py
import pygame

class SceneTrees:
    def __init__(self, game):
        self.game = game
        # Fondo
        self.bg = pygame.transform.scale(pygame.image.load("assets/images/trees.jpg"), (800, 600))
        # Personaje
        self.chibi = pygame.transform.scale(pygame.image.load("assets/images/ningning_chibi.png"), (80, 120))
        # Retratos
        self.portraits = {
            "neutral": pygame.transform.scale(pygame.image.load("assets/images/ningning_neutral.png"), (60, 60)),
            "sad": pygame.transform.scale(pygame.image.load("assets/images/ningning_sad.png"), (60, 60)),
            "smile": pygame.transform.scale(pygame.image.load("assets/images/ningning_smile.png"), (60, 60))
        }
        # Posición inicial
        self.x, self.y = 400, 500
        self.target_x, self.target_y = self.x, self.y
        self.speed = 4

        # Zona del árbol central (ajustado a tu foto)
        self.tree_area = pygame.Rect(350, 200, 200, 300)  # zona del tronco y ramas

        # Estado de la escena
        self.state = "narrator1"
        self.current_line = 0
        self.showing_item = None
        self.item_timer = 0
        self.choice_made = False

        # Música
        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.load("assets/audio/SUNSET.mp3")
            pygame.mixer.music.play(-1)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            # Si hay diálogo activo
            if self.state == "narrator1":
                lines = [
                    "El patio de la cabaña. Lugar donde Ning Ning y Tao solían jugar todo el tiempo.",
                    "Los árboles han crecido, y junto a ellos, Ning Ning también."
                ]
                if self.current_line < len(lines) - 1:
                    self.current_line += 1
                else:
                    self.state = "narrator2"
                    self.current_line = 0
                return

            elif self.state == "narrator2":
                lines = [
                    "El día está soleado, templado. Una suave brisa mueve las hojas de los árboles y los blancos pétalos de las flores.",
                    "Mechones del cabello de Ning Ning se mueven a la par, mientras ella observa sus alrededores.",
                    "En eso, sus ojos se detienen en una de las ramas del árbol; una cinta roja resalta en el escenario verdoso."
                ]
                if self.current_line < len(lines) - 1:
                    self.current_line += 1
                else:
                    self.state = "wait_click_tree"
                return

            # Esperar clic en el árbol
            elif self.state == "wait_click_tree":
                if self.tree_area.collidepoint(mx, my):
                    self.showing_item = "item_moño.png"
                    self.item_timer = 6.0
                    self.state = "dialog_ningning"
                    self.current_line = 0
                return

            # Diálogo de Ning Ning
            elif self.state == "dialog_ningning":
                lines = [
                    "Ah! Esta cinta...es mía!",
                    "Pensé que la había perdido... Veo que solo se quedó atorada aquí.",
                    "Me la llevaré conmigo, después de todo, fue un regalo de Tao."
                ]
                if self.current_line < len(lines) - 1:
                    self.current_line += 1
                else:
                    self.state = "choice"
                return

            elif self.state == "choice" and not self.choice_made:
                option_height = 40
                for i, opt in enumerate(["Volver a la cabaña", "Ir hacia el horizonte"]):
                    rect = pygame.Rect(300, 400 + i * 50, 200, option_height)
                    if rect.collidepoint(mx, my):
                        if self.game:
                            if i == 0:
                                self.game.decision = "llevar"  # NO, esto ya está hecho
                                self.game.final_type = "cabaña"
                            else:
                                self.game.final_type = "horizonte"
                        self.choice_made = True
                        if self.game:
                            self.game.change_scene("outro")
                        break
                return

            # Clic en cualquier lugar → mover personaje
            self.target_x = mx
            self.target_y = my

    def update(self, dt, screen=None):
        # Movimiento
        if abs(self.target_x - self.x) > self.speed:
            self.x += self.speed if self.x < self.target_x else -self.speed
        else:
            self.x = self.target_x
        if abs(self.target_y - self.y) > self.speed:
            self.y += self.speed if self.y < self.target_y else -self.speed
        else:
            self.y = self.target_y
        self.x = max(40, min(self.x, 760))
        self.y = max(40, min(self.y, 560))

        # Cuaderno
        if self.showing_item:
            self.item_timer -= dt
            if self.item_timer <= 0:
                self.showing_item = None

    def render(self, screen):
        screen.blit(self.bg, (0, 0))
        screen.blit(self.chibi, (int(self.x - 40), int(self.y - 60)))

        # Mostrar moño si está activo
        if self.showing_item:
            try:
                item = pygame.image.load(f"assets/images/{self.showing_item}")
                alpha = min(255, int(255 * (self.item_timer / 6.0)))
                item.set_alpha(alpha)
                screen.blit(item, (400 - item.get_width()//2, 300 - item.get_height()//2))
            except:
                pass

        font = pygame.font.SysFont(None, 24)

        # Narrador 1
        if self.state == "narrator1":
            lines = [
                "El patio de la cabaña. Lugar donde Ning Ning y Tao solían jugar todo el tiempo.",
                "Los árboles han crecido, y junto a ellos, Ning Ning también."
            ]
            self._draw_narrator(screen, lines[self.current_line])

        # Narrador 2
        elif self.state == "narrator2":
            lines = [
                "El día está soleado, templado. Una suave brisa mueve las hojas de los árboles y los blancos pétalos de las flores.",
                "Mechones del cabello de Ning Ning se mueven a la par, mientras ella observa sus alrededores.",
                "En eso, sus ojos se detienen en una de las ramas del árbol; una cinta roja resalta en el escenario verdoso."
            ]
            self._draw_narrator(screen, lines[self.current_line])

        # Diálogo de Ning Ning
        elif self.state == "dialog_ningning":
            lines = [
                "Ah! Esta cinta...es mía!",
                "Pensé que la había perdido... Veo que solo se quedó atorada aquí.",
                "Me la llevaré conmigo, después de todo, fue un regalo de Tao."
            ]
            self._draw_dialog(screen, lines[self.current_line], "smile")

        # Opciones finales
        elif self.state == "choice":
            box = pygame.Rect(250, 380, 300, 100)
            pygame.draw.rect(screen, (210,240,210), box)
            pygame.draw.rect(screen, (180,220,180), box, 3)
            opt1 = font.render("Volver a la cabaña", True, (40,60,40))
            opt2 = font.render("Ir hacia el horizonte", True, (40,60,40))
            screen.blit(opt1, (300, 400))
            screen.blit(opt2, (300, 450))

    def _draw_narrator(self, screen, text):
        box = pygame.Rect(50, 470, 700, 100)
        pygame.draw.rect(screen, (230,230,210), box)
        pygame.draw.rect(screen, (200,200,180), box, 3)
        font = pygame.font.SysFont(None, 24)
        words = text.split()
        lines = []
        current = ""
        for word in words:
            test = current + " " + word if current else word
            if font.size(test)[0] < 600:
                current = test
            else:
                lines.append(current)
                current = word
        lines.append(current)
        for i, line in enumerate(lines[:2]):
            txt = font.render(line, True, (40,40,40))
            screen.blit(txt, (120, 485 + i*25))

    def _draw_dialog(self, screen, text, portrait_key):
        box = pygame.Rect(50, 470, 700, 100)
        pygame.draw.rect(screen, (210,240,210), box)
        pygame.draw.rect(screen, (180,220,180), box, 3)
        font = pygame.font.SysFont(None, 24)
        words = text.split()
        lines = []
        current = ""
        for word in words:
            test = current + " " + word if current else word
            if font.size(test)[0] < 600:
                current = test
            else:
                lines.append(current)
                current = word
        lines.append(current)
        for i, line in enumerate(lines[:2]):
            txt = font.render(line, True, (40,60,40))
            screen.blit(txt, (120, 485 + i*25))
        screen.blit(self.portraits[portrait_key], (60, 485))