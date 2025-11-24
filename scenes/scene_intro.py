import pygame
import os

class SceneIntro:
    def __init__(self, game):
        self.game = game
        self.bg = pygame.image.load("assets/images/intro_jueguito.jpg")
        self.chibi = pygame.image.load("assets/images/ningning_chibi.png")
        self.chibi = pygame.transform.scale(self.chibi, (80, 120))
        
        self.portraits = {
            "sad": pygame.transform.scale(pygame.image.load("assets/images/ningning_sad.png"), (60, 60))
        }
        
        # Posición inicial (centro inferior)
        self.x = 400
        self.y = 500
        self.speed = 4
        
        self.dialog_lines = [
            "Prometí volver aquí un día, y aquí estoy. Ha pasado tanto tiempo desde entonces.",
            "La verdad, estuve considerando muchas cosas desde que ya no estás.",
            "Fue todo bastante inesperado, me dejaste solamente tus recuerdos pero... al menos, supongo, ya no estás sufriendo.",
            "Cuando venía en el tren, pude nombrar 39 pueblos al pasar, pero solo uno me dolió nombrarlo.",
            "Hoy voy en camino a la cabaña donde solíamos pasar tiempo juntos, donde mucho de nuestros recuerdos quedaron guardados. Veré qué cosas están sanas aún y qué otras se habrán deteriorado con el tiempo."
        ]
        self.line_index = 0
        self.dialog_active = True
        self.transition_area = pygame.Rect(700, 500, 100, 100)

        # Inicializar target_x y target_y
        self.target_x = self.x
        self.target_y = self.y

        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.load("assets/audio/沙耶の唄Silent Sorrow (ViolinPiano Cover).mp3")
            pygame.mixer.music.play(-1)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos
            if self.dialog_active:
                if self.line_index < len(self.dialog_lines) - 1:
                    self.line_index += 1
                else:
                    self.dialog_active = False
            else:
                # Guardamos el clic como destino (sin ajustar)
                self.target_x = mx
                self.target_y = my

                # En scene_intro.py, en handle_event:
                if self.transition_area.collidepoint(mx, my):
                    if self.game:
                        self.game.change_scene("exterior")

    def update(self, dt, screen):
        if not self.dialog_active:
            # Mover suavemente hacia el clic
            if abs(self.target_x - self.x) > self.speed:
                if self.x < self.target_x:
                    self.x += self.speed
                else:
                    self.x -= self.speed
            else:
                self.x = self.target_x

            if abs(self.target_y - self.y) > self.speed:
                if self.y < self.target_y:
                    self.y += self.speed
                else:
                    self.y -= self.speed
            else:
                self.y = self.target_y

            # Limitar dentro de la pantalla
            self.x = max(40, min(self.x, 760))  # margen 40px
            self.y = max(40, min(self.y, 560))

    def render(self, screen):
        screen.blit(self.bg, (0, 0))
        # Dibujar chibi centrado en (x, y)
        screen.blit(self.chibi, (int(self.x - self.chibi.get_width() // 2), int(self.y - self.chibi.get_height() // 2)))

        if self.dialog_active:
            box = pygame.Rect(50, 470, 700, 100)
            pygame.draw.rect(screen, (210, 240, 210), box)
            pygame.draw.rect(screen, (180, 220, 180), box, 3)
            
            font = pygame.font.SysFont(None, 24)
            words = self.dialog_lines[self.line_index].split()
            lines = []
            line = ""
            for word in words:
                test = line + word + " "
                if font.size(test)[0] < 600:
                    line = test
                else:
                    lines.append(line)
                    line = word + " "
            lines.append(line)

            for i, l in enumerate(lines[:3]):
                txt = font.render(l, True, (40, 60, 40))
                screen.blit(txt, (120, 485 + i * 25))

            screen.blit(self.portraits["sad"], (60, 485))