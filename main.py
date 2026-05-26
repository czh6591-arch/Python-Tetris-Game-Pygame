import pygame
import sys
from game import Game
from colors import Colors

pygame.init()

# ---------------------------------------------------------------------------
# Fonts (shared across screens)
# ---------------------------------------------------------------------------
title_font = pygame.font.Font(None, 40)
small_font = pygame.font.Font(None, 28)
big_font = pygame.font.Font(None, 60)

# Pre-rendered labels
score_label = title_font.render("Score", True, Colors.white)
next_label = title_font.render("Next", True, Colors.white)
game_over_label = title_font.render("GAME OVER", True, Colors.white)


# ===========================================================================
# Title Screen
# ===========================================================================
def title_screen():
    screen = pygame.display.set_mode((500, 620))
    pygame.display.set_caption("Python Tetris")

    header = big_font.render("TETRIS", True, Colors.white)
    single = title_font.render("Press 1 - Single Player", True, Colors.white)
    multi = title_font.render("Press 2 - Two Players", True, Colors.white)

    p1_controls = small_font.render("P1:  A/D Move  W Rotate  S Hard Drop", True, Colors.light_blue)
    p2_controls = small_font.render("P2:  Left/Right Move  Down Hard Drop", True, Colors.light_blue)
    hint = small_font.render("Arrow keys also work in single-player", True, Colors.light_blue)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return "single"
                if event.key == pygame.K_2:
                    return "two"

        screen.fill(Colors.dark_blue)
        screen.blit(header, header.get_rect(center=(250, 160)))
        screen.blit(single, single.get_rect(center=(250, 310)))
        screen.blit(multi, multi.get_rect(center=(250, 370)))
        screen.blit(p1_controls, p1_controls.get_rect(center=(250, 470)))
        screen.blit(p2_controls, p2_controls.get_rect(center=(250, 500)))
        screen.blit(hint, hint.get_rect(center=(250, 540)))
        pygame.display.update()


# ===========================================================================
# Single-Player Game
# ===========================================================================
def draw_panel_single(screen, game, score_rect, next_rect):
    """Draw the right-side info panel for single-player mode."""
    score_value = title_font.render(str(game.score), True, Colors.white)
    screen.fill(Colors.dark_blue)
    screen.blit(score_label, (365, 20))
    screen.blit(next_label, (375, 180))
    if game.game_over:
        screen.blit(game_over_label, (320, 450))
    pygame.draw.rect(screen, Colors.light_blue, score_rect, 0, 10)
    screen.blit(score_value, score_value.get_rect(
        centerx=score_rect.centerx, centery=score_rect.centery))
    pygame.draw.rect(screen, Colors.light_blue, next_rect, 0, 10)


def run_single_player():
    screen = pygame.display.set_mode((500, 620))
    pygame.display.set_caption("Python Tetris")

    score_rect = pygame.Rect(320, 55, 170, 60)
    next_rect = pygame.Rect(320, 215, 170, 180)

    game = Game()

    GAME_UPDATE = pygame.USEREVENT
    pygame.time.set_timer(GAME_UPDATE, 200)
    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

            if event.type == pygame.KEYDOWN:
                # Reset on any key when game is over
                if game.game_over:
                    game.reset()
                    continue

                # A or Left Arrow  -> move left
                if event.key in (pygame.K_a, pygame.K_LEFT):
                    game.move_left()
                # D or Right Arrow -> move right
                if event.key in (pygame.K_d, pygame.K_RIGHT):
                    game.move_right()
                # S or Down Arrow  -> hard drop
                if event.key in (pygame.K_s, pygame.K_DOWN):
                    rows = game.hard_drop()
                    game.update_score(0, rows)
                # W or Up Arrow    -> rotate
                if event.key in (pygame.K_w, pygame.K_UP):
                    game.rotate()

            if event.type == GAME_UPDATE and not game.game_over:
                game.move_down()

        # Drawing
        draw_panel_single(screen, game, score_rect, next_rect)
        # next_rect center = (320+85, 215+90) = (405, 305)
        game.draw(screen, offset_x=11, offset_y=11,
                  next_center_x=405, next_center_y=305)
        pygame.display.update()
        clock.tick(60)


# ===========================================================================
# Two-Player Game
# ===========================================================================
# Window dimensions
TWO_P_WIDTH = 960
TWO_P_HEIGHT = 640

# Board: 10 cols x 20 rows x 30px = 300 x 600
# Layout (left to right):
#   [10..310]   P1 board          (300 wide)
#   [330..470]  P1 info panel     (140 wide)
#   [470..490]  VS divider        (20 wide)
#   [490..630]  P2 info panel     (140 wide)
#   [650..950]  P2 board          (300 wide)
#   margins: 10px each side, 20px top/bottom

P1_BOARD_X = 10
P1_BOARD_Y = 20
P2_BOARD_X = 650
P2_BOARD_Y = 20

P1_PANEL_X = 330            # right of P1 board
P2_PANEL_X = 490            # left of P2 board
PANEL_Y = 20
PANEL_W = 140
PANEL_H = 600


def draw_player_panel(screen, game, panel_x, label_text):
    """Draw one player's side panel. Returns next-box center for preview drawing."""
    cx = panel_x + PANEL_W // 2

    panel_bg = pygame.Rect(panel_x, PANEL_Y, PANEL_W, PANEL_H)
    pygame.draw.rect(screen, (34, 34, 90), panel_bg, 0, 8)     # subtle darker background
    pygame.draw.rect(screen, Colors.light_blue, panel_bg, 2, 8)  # border

    # Player label
    lbl = title_font.render(label_text, True, Colors.white)
    screen.blit(lbl, lbl.get_rect(centerx=cx, centery=PANEL_Y + 40))

    # Controls hint (small text below label)
    hint1 = small_font.render("(WASD)" if panel_x < TWO_P_WIDTH // 2 else "(Arrows)",
                              True, Colors.light_blue)
    screen.blit(hint1, hint1.get_rect(centerx=cx, centery=PANEL_Y + 75))

    # Score label + value
    sc_lbl = small_font.render("Score", True, Colors.white)
    screen.blit(sc_lbl, sc_lbl.get_rect(centerx=cx, centery=PANEL_Y + 125))

    score_box = pygame.Rect(panel_x + 10, PANEL_Y + 150, PANEL_W - 20, 55)
    pygame.draw.rect(screen, Colors.light_blue, score_box, 0, 10)
    sc_val = title_font.render(str(game.score), True, Colors.white)
    screen.blit(sc_val, sc_val.get_rect(center=score_box.center))

    # Next label + preview box
    nx_lbl = small_font.render("Next", True, Colors.white)
    screen.blit(nx_lbl, nx_lbl.get_rect(centerx=cx, centery=PANEL_Y + 240))

    next_box = pygame.Rect(panel_x + 10, PANEL_Y + 265, PANEL_W - 20, 170)
    pygame.draw.rect(screen, Colors.light_blue, next_box, 0, 10)

    # Return center of next_box for draw_next_block to use
    return next_box.centerx, next_box.centery


def run_two_player():
    screen = pygame.display.set_mode((TWO_P_WIDTH, TWO_P_HEIGHT))
    pygame.display.set_caption("Python Tetris - 2 Players")

    p1_game = Game()
    p2_game = Game()

    GAME_UPDATE = pygame.USEREVENT
    pygame.time.set_timer(GAME_UPDATE, 200)
    clock = pygame.time.Clock()

    game_ended = False          # latched True as soon as ANY player's game ends
    winner_text = ""

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

            if event.type == pygame.KEYDOWN:
                # Escape always returns to menu
                if event.key == pygame.K_ESCAPE:
                    return

                # When game ended: Enter restarts, ignore other keys
                if game_ended:
                    if event.key == pygame.K_RETURN:
                        p1_game.reset()
                        p2_game.reset()
                        game_ended = False
                        winner_text = ""
                    continue

                # ---- Live-game input ----
                # P1 controls (WASD)
                if event.key == pygame.K_a:
                    p1_game.move_left()
                elif event.key == pygame.K_d:
                    p1_game.move_right()
                elif event.key == pygame.K_w:
                    p1_game.rotate()
                elif event.key == pygame.K_s:
                    rows = p1_game.hard_drop()
                    p1_game.update_score(0, rows)

                # P2 controls (Arrow keys)
                if event.key == pygame.K_LEFT:
                    p2_game.move_left()
                elif event.key == pygame.K_RIGHT:
                    p2_game.move_right()
                elif event.key == pygame.K_DOWN:
                    rows = p2_game.hard_drop()
                    p2_game.update_score(0, rows)

            # Auto-drop: only while NEITHER player's game is over
            if event.type == GAME_UPDATE and not game_ended:
                if not p1_game.game_over:
                    p1_game.move_down()
                if not p2_game.game_over:
                    p2_game.move_down()

        # Latch game-over the moment either player dies.
        # Check individual flags so we can tell who lost first when both
        # die in the same frame (simultaneous auto-drop -> DRAW).
        if not game_ended and (p1_game.game_over or p2_game.game_over):
            game_ended = True
            if p1_game.game_over and p2_game.game_over:
                winner_text = "DRAW!"
            elif p1_game.game_over:
                winner_text = "Player 2 Wins!"
            else:
                winner_text = "Player 1 Wins!"
            # Freeze both flags so nothing can tick afterwards
            p1_game.game_over = True
            p2_game.game_over = True

        # Drawing
        screen.fill(Colors.dark_blue)

        # Draw boards first (underneath panels would be wrong anyway)
        # Panels are drawn at x=330..470 / 490..630, no overlap with boards.

        # P1 board + panel
        p1_next_cx, p1_next_cy = draw_player_panel(
            screen, p1_game, P1_PANEL_X, "Player 1")
        p1_game.draw(screen, offset_x=P1_BOARD_X, offset_y=P1_BOARD_Y,
                     next_center_x=p1_next_cx, next_center_y=p1_next_cy)

        # P2 board + panel
        p2_next_cx, p2_next_cy = draw_player_panel(
            screen, p2_game, P2_PANEL_X, "Player 2")
        p2_game.draw(screen, offset_x=P2_BOARD_X, offset_y=P2_BOARD_Y,
                     next_center_x=p2_next_cx, next_center_y=p2_next_cy)

        # VS divider in the center gap
        vs_label = big_font.render("VS", True, Colors.white)
        screen.blit(vs_label, vs_label.get_rect(center=(TWO_P_WIDTH // 2, TWO_P_HEIGHT // 2)))

        # Controls hint at the bottom
        controls_line = small_font.render(
            "P1: A/D W S   |   P2: Left/Right Down   |   Enter: Restart   |   Esc: Menu",
            True, Colors.white
        )
        screen.blit(controls_line, controls_line.get_rect(
            center=(TWO_P_WIDTH // 2, TWO_P_HEIGHT - 12)))

        # Game-over overlay
        if game_ended:
            overlay = pygame.Surface((TWO_P_WIDTH, TWO_P_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 160))
            screen.blit(overlay, (0, 0))

            result = big_font.render(winner_text, True, Colors.white)
            screen.blit(result, result.get_rect(
                center=(TWO_P_WIDTH // 2, TWO_P_HEIGHT // 2 - 40)))

            sub = title_font.render("Press ENTER to restart  |  ESC for menu",
                                    True, Colors.white)
            screen.blit(sub, sub.get_rect(
                center=(TWO_P_WIDTH // 2, TWO_P_HEIGHT // 2 + 30)))

        pygame.display.update()
        clock.tick(60)


# ===========================================================================
# Entry Point
# ===========================================================================
if __name__ == "__main__":
    mode = title_screen()
    if mode == "single":
        run_single_player()
    else:
        run_two_player()
    pygame.quit()
    sys.exit()
