import pygame

class SceneInterior:
    def __init__(self, game):
        self.game = game
        self.bg = pygame.transform.scale(pygame.image.load("assets/images/interior.jpg"), (800, 600))
        self.chibi = pygame.transform.scale(pygame.image.load("assets/images/ningning_chibi.png"), (80, 120))
        self.portrait_neutral = pygame.transform.scale(pygame.image.load("assets/images/ningning_neutral.png"), (60, 60))
        self.portrait_sad = pygame.transform.scale(pygame.image.load("assets/images/ningning_sad.png"), (60, 60))
        
        self.x, self.y = 150, 450
        self.target_x, self.target_y = self.x, self.y
        self.speed = 4
        self.exit_area = pygame.Rect(120, 420, 100, 100)
        self.notebook_area = pygame.Rect(200, 300, 150, 100)  # 🔴 Ajusta si es necesario

        # Estados: "dialog1" → "idle" → "cuaderno_dialog" → "choice"
        self.state = "dialog1"
        self.current_line = 0
        self.showing_item = None
        self.item_timer = 0
        self.choice_made = False

        # Música
        pygame.mixer.music.stop()
        try:
            pygame.mixer.music.load("assets/audio/SUNSET.mp3")
            pygame.mixer.music.play(-1)
        except:
            pygame.mixer.music.load("assets/audio/沙耶の唄Silent Sorrow (ViolinPiano Cover).mp3")
            pygame.mixer.music.play(-1)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            # Salir
            if self.exit_area.collidepoint(mx, my):
                if self.game:
                    self.game.change_scene("exterior")
                return

            # --- Diálogo inicial ---
            if self.state == "dialog1":
                if self.current_line < 2:  # 3 líneas: 0,1,2
                    self.current_line += 1
                else:
                    self.state = "idle"
                    self.current_line = 0
                return

            # --- Modo libre: moverse o clicar en cuaderno ---
            if self.state == "idle":
                if self.notebook_area.collidepoint(mx, my):
                    self.showing_item = "item_cuaderno.png"
                    self.item_timer = 6.0
                    self.state = "cuaderno_dialog"
                    self.current_line = 0
                else:
                    # Mover personaje
                    self.target_x = mx
                    self.target_y = my
                return

            # --- Diálogo del cuaderno ---
            if self.state == "cuaderno_dialog":
                if self.current_line < 1:  # 2 líneas
                    self.current_line += 1
                else:
                    self.state = "narrator1"
                return

            # --- Narrador 1 ---
            if self.state == "narrator1":
                self.state = "narrator2"
                return

            # --- Narrador 2 ---
            if self.state == "narrator2":
                self.state = "dialog_ningning"
                return

            # --- Diálogo de Ning Ning ---
            if self.state == "dialog_ningning":
                self.state = "narrator_final"
                return

            # --- Narrador final ---
            if self.state == "narrator_final":
                self.state = "choice"
                return

            # --- Opciones ---
            if self.state == "choice" and not self.choice_made:
                if pygame.Rect(300, 400, 200, 40).collidepoint(mx, my):
                    if self.game:
                        self.game.decision = "llevar"
                    self.choice_made = True
                    if self.game:
                        self.game.change_scene("trees")  # ⭐⭐⭐ AQUÍ
                    return
                elif pygame.Rect(300, 450, 200, 40).collidepoint(mx, my):
                    if self.game:
                        self.game.decision = "dejar"
                    self.choice_made = True
                    if self.game:
                        self.game.change_scene("trees")  # ⭐⭐⭐ AQUÍ
                    return

            # Mover en otros casos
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

        # 🔴 DIBUJAR ZONA DEL CUADERNO (para depurar)
        pygame.draw.rect(screen, (255, 0, 0), self.notebook_area, 2)

        font = pygame.font.SysFont(None, 24)

        # Diálogo inicial
        if self.state == "dialog1":
            lines = [
                "Tal como imaginaba, casi todo sigue igual.",
                "Eh? Reconozco ese cuaderno.",
                "Era de Tao. Solía dibujar en él."
            ]
            self._draw_dialog(screen, lines[self.current_line], self.portrait_neutral)

        # Diálogo del cuaderno
        elif self.state == "cuaderno_dialog":
            lines = [
                "'Lista de cosas que hacer antes de cumplir 25'",
                "1. Ver el mar, 2. Aprender a tocar el guzheng, 3. Volver a la cabaña junto a Ning Ning..."
            ]
            self._draw_dialog(screen, lines[self.current_line], self.portrait_neutral)

        # Narrador 1
        elif self.state == "narrator1":
            self._draw_narrator(screen, "Dos de ellas están tachadas.")

        # Narrador 2
        elif self.state == "narrator2":
            self._draw_narrator(screen, "En el rostro de Ning Ning aparece un seño fruncido. Tal vez de confusión, sorpresa o tristeza.")

        # Diálogo de Ning Ning
        elif self.state == "dialog_ningning":
            self._draw_dialog(screen, "Tao... Pensabas volver aquí conmigo?", self.portrait_sad)

        # Narrador final
        elif self.state == "narrator_final":
            text = "En la lista, hay un par de cosas que aún no se han completado. Ning Ning observa detenidamente cada una; hay cosas las cuales Tao nunca había mencionado antes que deseaba hacer."
            self._draw_narrator(screen, text)

        # Opciones
        elif self.state == "choice":
            pygame.draw.rect(screen, (210,240,210), (250, 380, 300, 100))
            pygame.draw.rect(screen, (180,220,180), (250, 380, 300, 100), 3)
            screen.blit(font.render("Llevar el cuaderno contigo", True, (40,60,40)), (300, 400))
            screen.blit(font.render("Dejarlo donde estaba", True, (40,60,40)), (300, 450))

        # Cuaderno
        if self.showing_item:
            try:
                item = pygame.image.load(f"assets/images/{self.showing_item}")
                alpha = min(255, int(255 * (self.item_timer / 6.0)))
                item.set_alpha(alpha)
                screen.blit(item, (400 - item.get_width()//2, 300 - item.get_height()//2))
            except:
                pass

    def _draw_dialog(self, screen, text, portrait):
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
        screen.blit(portrait, (60, 485))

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
        for i, line in enumerate(lines[:3]):
            txt = font.render(line, True, (40,40,40))
            screen.blit(txt, (120, 485 + i*25))