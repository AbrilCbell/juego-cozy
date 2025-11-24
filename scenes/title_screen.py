# scenes/title_screen.py
import pygame

class SceneTitle:
    def __init__(self, game):
        self.game = game
        # Usa el mismo fondo que la primera escena
        self.bg = pygame.transform.scale(
            pygame.image.load("assets/images/intro_jueguito.jpg"), (800, 600)
        )
        # Música de fondo (puedes usar la misma ambiental)
        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.load("assets/audio/沙耶の唄Silent Sorrow (ViolinPiano Cover).mp3")
            pygame.mixer.music.play(-1)

        # Botón "Jugar"
        self.play_button = pygame.Rect(350, 400, 100, 50)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos
            if self.play_button.collidepoint(mx, my):
                if self.game:
                    self.game.change_scene("intro")  # inicia la historia
        elif event.type == pygame.QUIT:
            pygame.quit()
            exit()

    def update(self, dt, screen=None):
        pass

    def render(self, screen):
        # Fondo
        screen.blit(self.bg, (0, 0))

        # Título del juego
        font_title = pygame.font.SysFont(None, 60)
        title = font_title.render("Mañana en la Colina del Té", True, (255, 255, 255))
        # Sombra para mejor legibilidad
        shadow = font_title.render("Mañana en la Colina del Té", True, (0, 0, 0))
        screen.blit(shadow, (402 - title.get_width() // 2, 152))
        screen.blit(title, (400 - title.get_width() // 2, 150))

        # Botón "Jugar"
        mouse_pos = pygame.mouse.get_pos()
        button_color = (180, 220, 180) if self.play_button.collidepoint(mouse_pos) else (210, 240, 210)
        pygame.draw.rect(screen, button_color, self.play_button)
        pygame.draw.rect(screen, (150, 200, 150), self.play_button, 3)

        font_button = pygame.font.SysFont(None, 32)
        play_text = font_button.render("Jugar", True, (40, 60, 40))
        screen.blit(play_text, (self.play_button.centerx - play_text.get_width() // 2,
                                self.play_button.centery - play_text.get_height() // 2))