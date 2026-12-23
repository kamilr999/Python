"""Quaternion 3D Studio: sterowanie obrotem sześcianu za pomocą kwaternionów.

Sterowanie:
    Strzałki - obrót wokół osi X i Y
    Q / E    - obrót wokół osi Z
    Spacja   - automatyczny obrót
    R        - reset orientacji
    I        - pokazanie lub ukrycie informacji o kwaternionie
    Esc      - wyjście
"""


import pygame

from objects import Cube
from quaternion import Quaternion
from renderer import Renderer
from rotation import quaternion_from_axis_angle
from vector3 import Vector3


WIDTH = 1000
HEIGHT = 700
FPS = 60
ROTATION_STEP = 3

CONTROLS = {
    pygame.K_LEFT: (Vector3(0, 1, 0), -ROTATION_STEP),
    pygame.K_RIGHT: (Vector3(0, 1, 0), ROTATION_STEP),
    pygame.K_UP: (Vector3(1, 0, 0), -ROTATION_STEP),
    pygame.K_DOWN: (Vector3(1, 0, 0), ROTATION_STEP),
    pygame.K_q: (Vector3(0, 0, 1), -ROTATION_STEP),
    pygame.K_e: (Vector3(0, 0, 1), ROTATION_STEP)
}


def draw_text(screen, font, text, position):
    screen.blit(font.render(text, True, (235, 235, 235)), position)


def main():
    pygame.init()
    pygame.display.set_caption("Wizualizaja Obrotu 3D")

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    title_font = pygame.font.SysFont("arial", 28, bold=True)
    text_font = pygame.font.SysFont("consolas", 18)

    cube = Cube(size=2)
    renderer = Renderer(WIDTH, HEIGHT)
    rotation = Quaternion()
    automatic_rotation = False
    show_details = True
    running = True

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    automatic_rotation = not automatic_rotation
                elif event.key == pygame.K_r:
                    rotation = Quaternion()
                elif event.key == pygame.K_i:
                    show_details = not show_details

        keys = pygame.key.get_pressed()

        for key, (axis, angle) in CONTROLS.items():
            if keys[key]:
                rotation = quaternion_from_axis_angle(axis, angle) * rotation

        if automatic_rotation:
            rotation = quaternion_from_axis_angle(
                Vector3(0, 1, 0), 0.7
            ) * rotation

        rotation = rotation.normalize()

        screen.fill((20, 24, 34))
        draw_text(screen, title_font, "WIZUALIZACJA OBROTU 3D", (30, 25))
        renderer.draw_cube(screen, cube, rotation)

        draw_text(screen, text_font, "Sterowanie:", (30, 570))
        draw_text(screen, text_font, "Strzalki: obrot X/Y", (30, 598))
        draw_text(screen, text_font, "Q / E: obrot Z", (30, 622))
        draw_text(screen, text_font, "Spacja: automatyczny obrot", (30, 646))
        draw_text(screen, text_font, "R: reset | I: informacje | Esc: wyjscie", (30, 670))

        if show_details:
            draw_text(screen, text_font, "Aktualny kwaternion:", (690, 100))
            for index, value in enumerate(
                (rotation.a, rotation.b, rotation.c, rotation.d)
            ):
                draw_text(
                    screen, text_font,
                    f"{'abcd'[index]} = {value: .4f}",
                    (690, 135 + index * 30)
                )
            draw_text(screen, text_font, f"Norma = {rotation.norm():.4f}", (690, 265))
            state = "wlaczony" if automatic_rotation else "wylaczony"
            draw_text(screen, text_font, f"Automatyczny obrot: {state}", (690, 305))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
