import pygame

from escoba.actions import Action, Input
from escoba.core.card import Card, Suit
from escoba.core.result import GameResult, RoundResult
from escoba.core.rules import new_game, start_round
from escoba.graphics.colors import Color
from escoba.scenes.play import PlayScene
from escoba.scenes.scene import Scene
from escoba.ui.button import Button

_ROUND_CATS = (
    ("most_cards", "round_cat_most_cards"),
    ("most_oros", "round_cat_most_oros"),
    ("most_sevens", "round_cat_most_sevens"),
    ("velo", "round_cat_velo"),
    ("escobas", "round_cat_escobas")
)

def _draw_over_play(scene, surface, dt):
    # board stays under the modal
    scene.play.draw(surface, dt)

    veil = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
    veil.fill((0, 0, 0, 120))
    surface.blit(veil, (0, 0))

    scene.draw_elements(surface, clear=False)

def round_lines(ctx, game, result: RoundResult):
    names = [player.name for player in game.players]

    def fmt(label, values):
        parts = ", ".join(f"{name}: {value}" for name, value in zip(names, values))
        return f"{label}: {parts}"

    lines = [
        fmt(ctx.text(string_id), [getattr(entry, attr) for entry in result.breakdown])
        for attr, string_id in _ROUND_CATS
    ]
    lines.append(fmt(ctx.text("round_cat_round_points"), [entry.round_total for entry in result.breakdown]))
    lines.append(fmt(ctx.text("round_cat_total"), result.totals))
    return lines

# fanned behind the title: the four sevens and a sota
_MENU_FAN = (Card(Suit.BASTOS, 7), Card(Suit.COPAS, 7), Card(Suit.OROS, 7),
             Card(Suit.ESPADAS, 7), Card(Suit.OROS, 10))

class MenuScene(Scene):
    def __init__(self, ctx):
        super().__init__(ctx)
        center_x = ctx.surface.get_rect().centerx
        buttons = [(ctx.text("menu_start"), Action.SELECT),
                   (ctx.text("menu_help"), Action.HELP),
                   (ctx.text("menu_exit"), Action.QUIT)]
        for index, (label, action) in enumerate(buttons):
            rect = pygame.Rect(0, 0, 260, 44)
            rect.midtop = (center_x, 380 + index * 58)
            button = Button(rect, label, True, action)
            button.set_goal(rect.topleft, snap=True)
            self.add(button)

    def on_input(self, bound: Input):
        if bound.action == Action.SELECT:
            return PlayScene(self.ctx)
        if bound.action == Action.HELP:
            return HelpScene(self)
        if bound.action == Action.QUIT:
            pygame.event.post(pygame.event.Event(pygame.QUIT))
        return None

    def draw(self, surface, dt):
        surface.fill(self.bg.value)
        resources, center_x = self.ctx.resources, surface.get_rect().centerx

        for index, card in enumerate(_MENU_FAN):
            offset = index - (len(_MENU_FAN) - 1) / 2
            image = pygame.transform.rotozoom(resources.card_faces[card], -offset * 12, 1.0)
            surface.blit(image, image.get_rect(center=(center_x + offset * 48, 130 + abs(offset) * 10)))

        title = resources.title_font.render(self.ctx.text("menu_title"), True, Color.WHITE.value)
        surface.blit(title, title.get_rect(center=(center_x, 270)))
        tagline = resources.text_font.render(self.ctx.text("menu_tagline"), True, Color.SILVER.value)
        surface.blit(tagline, tagline.get_rect(center=(center_x, 318)))

        self.draw_elements(surface, clear=False)

class HelpScene(Scene):
    # the rules; Back or Esc returns to the menu
    handles_escape = True

    def __init__(self, menu):
        super().__init__(menu.ctx)
        self.menu = menu
        ctx = menu.ctx
        rules = ctx.text("help_rules").strip().splitlines()
        self.add_overlay(ctx.text("help_title"), rules, [(ctx.text("help_back"), Action.CANCEL)])

    def on_input(self, bound: Input):
        # Back is the only button, so Space on it lands here as CANCEL
        if bound.action in (Action.CANCEL, Action.QUIT, Action.HELP):
            return self.menu
        return None

class RoundOverScene(Scene):
    def __init__(self, play, result: RoundResult):
        super().__init__(play.ctx)
        self.play = play
        ctx = play.ctx
        self.add_overlay(
            ctx.text("round_over_title"),
            round_lines(ctx, play.game, result),
            [(ctx.text("round_continue"), Action.SELECT)])

    def on_input(self, bound: Input):
        if bound.action == Action.SELECT:
            start_round(self.play.game)
            self.play.clear_selection()
            self.play.sync()
            return self.play
        return None

    def draw(self, surface, dt):
        _draw_over_play(self, surface, dt)

class PauseScene(Scene):
    def __init__(self, play):
        super().__init__(play.ctx)
        self.play = play
        ctx = play.ctx
        self.add_overlay(
            ctx.text("pause_title"),
            [ctx.text("pause_line")],
            [(ctx.text("pause_resume"), Action.CANCEL),
             (ctx.text("pause_menu"), Action.SELECT),
             (ctx.text("pause_quit"), Action.QUIT)])

    def on_input(self, bound: Input):
        if bound.action == Action.CANCEL:
            return self.play
        if bound.action == Action.SELECT:
            return MenuScene(self.ctx)
        if bound.action == Action.QUIT:
            pygame.event.post(pygame.event.Event(pygame.QUIT))
        return None

    def draw(self, surface, dt):
        _draw_over_play(self, surface, dt)

class GameOverScene(Scene):
    def __init__(self, play, result: GameResult):
        super().__init__(play.ctx)
        self.play = play
        ctx = play.ctx
        winner = next(player for player in result.players if player.id == result.winner_id)
        scores = dict(result.scores)
        lines = [ctx.text("winner_line", name=winner.name)]
        lines.extend(
            ctx.text("score_line", name=player.name, score=scores[player.id])
            for player in result.players)
        lines.append(ctx.text("rematch_prompt"))

        self.add_overlay(
            ctx.text("game_over_title"),
            lines,
            [(ctx.text("rematch_yes"), Action.SELECT), (ctx.text("rematch_no"), Action.CANCEL)])

    def on_input(self, bound: Input):
        if bound.action == Action.SELECT:
            self.play.game = new_game(self.play.ctx.players)
            self.play.clear_selection()
            self.play.sync()
            return self.play

        if bound.action == Action.CANCEL:
            return MenuScene(self.play.ctx)

        return None

    def draw(self, surface, dt):
        _draw_over_play(self, surface, dt)
