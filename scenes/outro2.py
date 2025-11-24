# scenes/outro2.py
import pygame

class SceneOutro2:
    def __init__(self, game):
        self.game = game
        self.bg = pygame.transform.scale(pygame.image.load("assets/images/outro2.jpg"), (800, 600))
        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.load("assets/audio/SUNSET.mp3")
            pygame.mixer.music.play(-1)

        # Diálogo del narrador
        self.text = (
            "El viento lleva pétalos lejos del valle. Ning Ning camina sin mirar atrás. "
            "No sabe si encontrará el mar, ni si aprenderá a tocar el guzheng... "
            "pero lleva consigo lo esencial: la certeza de que amó, y fue amada. "
            "Y eso basta, por ahora."
        )

    def handle_event(self, event):
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            pygame.quit()
            exit()

    def update(self, dt, screen=None):
        pass

    def render(self, screen):
        screen.blit(self.bg, (0, 0))
        self._draw_narrator(screen, self.text)

    def _draw_narrator(self, screen, text):
        box = pygame.Rect(50, 450, 700, 120)
        pygame.draw.rect(screen, (230, 230, 210), box)
        pygame.draw.rect(screen, (200, 200, 180), box, 3)
        font = pygame.font.SysFont(None, 22)
        words = text.split()
        lines = []
        current = ""
        for word in words:
            test = current + " " + word if current else word
            if font.size(test)[0] < 650:
                current = test
            else:
                lines.append(current)
                current = word
        if current:
            lines.append(current)
        for i, line in enumerate(lines[:3]):
            txt = font.render(line, True, (40, 40, 40))
            screen.blit(txt, (70, 460 + i * 25))