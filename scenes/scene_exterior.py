import pygame
import os

class SceneExterior:
    def __init__(self, game):
        self.game = game
        self.bg = pygame.transform.scale(pygame.image.load("assets/images/cabaña_exterior.jpg"), (800, 600))
        self.chibi = pygame.transform.scale(pygame.image.load("assets/images/ningning_chibi.png"), (80, 120))
        self.portraits = {
            "smile": pygame.transform.scale(pygame.image.load("assets/images/ningning_smile.png"), (60, 60))
        }
        self.x, self.y = 100, 500
        self.target_x, self.target_y = self.x, self.y
        self.speed = 4

        self.dialog_lines = [
            "Si todo hubiera salido bien, hoy te vería aquí, con una sonrisa.",
            "Estaríamos juntos, recordando momentos de nuestra infancia.",
            "Aún así, no me siento tan sola aquí."
        ]
        self.current_line = 0
        self.dialog_active = True

        # 🔷 ZONA DE LA PUERTA: ajusta según tu imagen
        self.door_area = pygame.Rect(400, 250, 100, 150)
        # 🔷 ZONA DE TRANSICIÓN AL CEREZO
        self.tree_transition = pygame.Rect(700, 500, 100, 100)

        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.load("assets/audio/沙耶の唄Silent Sorrow (ViolinPiano Cover).mp3")
            pygame.mixer.music.play(-1)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            # Diálogo inicial
            if self.dialog_active:
                if self.current_line < len(self.dialog_lines) - 1:
                    self.current_line += 1
                else:
                    self.dialog_active = False
                return

            # 🔷 Clic en la PUERTA → sonido + ir a interior
            if self.door_area.collidepoint(mx, my):
                try:
                    sound = pygame.mixer.Sound("assets/audio/Sonido Puerta Abierta y Cerrada.mp3")
                    sound.play()
                except:
                    print("Sonido no encontrado")
                if self.game:
                    self.game.change_scene("interior")
                return

            # 🔷 Clic en esquina → ir al cerezo
            if self.tree_transition.collidepoint(mx, my):
                if self.game:
                    self.game.change_scene("trees")
                return

            # Mover personaje
            self.target_x = mx
            self.target_y = my

    def update(self, dt, screen=None):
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

    def render(self, screen):
        screen.blit(self.bg, (0, 0))
        screen.blit(self.chibi, (int(self.x - self.chibi.get_width()//2), int(self.y - self.chibi.get_height()//2)))
        if self.dialog_active:
            box = pygame.Rect(50, 470, 700, 100)
            pygame.draw.rect(screen, (210,240,210), box)
            pygame.draw.rect(screen, (180,220,180), box, 3)
            font = pygame.font.SysFont(None, 24)
            lines = []
            for word in self.dialog_lines[self.current_line].split():
                test = (lines[-1] + " " + word) if lines else word
                if font.size(test)[0] < 600:
                    if lines: lines[-1] = test
                    else: lines.append(test)
                else:
                    lines.append(word)
            for i, line in enumerate(lines[:2]):
                txt = font.render(line, True, (40,60,40))
                screen.blit(txt, (120, 485 + i*25))
            screen.blit(self.portraits["smile"], (60, 485))