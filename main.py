import pygame
import sys
from scenes.title_screen import SceneTitle
from scenes.scene_intro import SceneIntro
from scenes.scene_exterior import SceneExterior
from scenes.scene_interior import SceneInterior
from scenes.scene_trees import SceneTrees
from scenes.outro1 import SceneOutro1
from scenes.outro2 import SceneOutro2

class Game:
    def __init__(self, screen):
        self.screen = screen
        self.current_scene = None
        self.scene_name = None

    def change_scene(self, scene_name):
        if scene_name == "title":
            self.current_scene = SceneTitle(self)
        elif scene_name == "intro":
            self.current_scene = SceneIntro(self)
        elif scene_name == "exterior":
            self.current_scene = SceneExterior(self)
        elif scene_name == "interior":
            self.current_scene = SceneInterior(self)
        elif scene_name == "trees":
            self.current_scene = SceneTrees(self)
        elif scene_name == "outro":
            decision_cuaderno = getattr(self, 'decision', None)
            decision_cerezo = getattr(self, 'final_type', None)
            if decision_cuaderno == "llevar" and decision_cerezo == "cabaña":
                self.current_scene = SceneOutro1(self)
            else:
                self.current_scene = SceneOutro2(self)
        self.scene_name = scene_name

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mañana en la Colina del Té")
clock = pygame.time.Clock()

game = Game(screen)
game.change_scene("title")  # ⭐⭐⭐ INICIA EN LA PANTALLA DE TÍTULO

running = True
while running:
    dt = clock.tick(60) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if game.current_scene:
            game.current_scene.handle_event(event)

    if game.current_scene:
        game.current_scene.update(dt, screen)
        game.current_scene.render(screen)

    pygame.display.flip()

pygame.quit()
sys.exit()