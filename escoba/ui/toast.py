from escoba.graphics.colors import Color
from escoba.ui.element import Element, panel

class Toast(Element):
    # floating label: rises, then fades out over the last third of its life
    DURATION = 1.4

    def __init__(self, text: str, center, color=Color.WHITE):
        super().__init__()
        self.text, self.center, self.color = text, center, color
        self.age = 0.0

    @property
    def done(self) -> bool:
        return self.age >= self.DURATION

    def hit(self, pos) -> bool:
        return False  # clicks pass through to the cards

    def update(self, dt: float):
        self.age += dt

    def draw(self, surface, resources, focused: bool = False):
        t = min(1.0, self.age / self.DURATION)
        alpha = int(255 * min(1.0, 3 * (1 - t)))
        text = resources.text_font.render(self.text, True, self.color.value)
        text.set_alpha(alpha)
        x, y = self.center
        box = text.get_rect(center=(x, y - 40 * t)).inflate(32, 16)
        panel(surface, box, radius=box.height // 2, alpha=min(alpha, 230))
        surface.blit(text, text.get_rect(center=box.center))
