# Full AI code
import sys
import pygame

IS_WINDOWS = sys.platform == "win32"

if IS_WINDOWS:
    try:
        from winotify import Notification, audio
        HAS_WINOTIFY = True
    except ImportError:
        HAS_WINOTIFY = False
else:
    HAS_WINOTIFY = False

def send_win_toast(text, win_title, app_id="AkaSide"):
    if HAS_WINOTIFY:
        try:
            toast = Notification(app_id=app_id, title=win_title, msg=text, duration="short")
            toast.set_audio(audio.Default, loop=False)
            toast.show()
        except Exception:
            pass

class NotificationManager:
    def __init__(self, app_id="AkaSide", font_size=28):
        self.app_id = app_id
        self.text = ""
        self.timer = 0
        self.font = pygame.font.Font(None, font_size)

    def send(self, text, duration_frames=180, win_toast=True, win_title=None):
        self.text = text
        self.timer = duration_frames

        if win_toast and IS_WINDOWS and HAS_WINOTIFY:
            try:
                toast = Notification(
                    app_id=self.app_id,
                    title=win_title or self.app_id,
                    msg=text,
                    duration="short"
                )
                toast.set_audio(audio.Default, loop=False)
                toast.show()
            except Exception:
                pass

    def draw(self, screen, pos=(20, 20), color=(255, 220, 100)):
        if self.timer > 0:
            surf = self.font.render(self.text, True, color)
            screen.blit(surf, pos)
            self.timer -= 1

class MusicBanner:
    def __init__(self, screen_w, screen_h, font):
        self.screen_w = screen_w
        self.screen_h = screen_h
        self.font = font
        
        self.angle = 0.0
        self.timer = None
        self.visible = False
        self.alpha = 0
        
        self.panel_h = int(self.screen_h * 0.065)
        self.margin = int(self.screen_h * 0.025)
        self.pad = int(self.panel_h * 0.22)
        disc_size = int(self.panel_h * 0.78)
        
        self.disc_orig = self._create_vinyl_surface(disc_size)
        self.text_surf = None

    def _create_vinyl_surface(self, size):
        surf = pygame.Surface((size, size), pygame.SRCALPHA)
        c = size // 2
        pygame.draw.circle(surf, (20, 20, 24), (c, c), c)
        pygame.draw.circle(surf, (45, 45, 52), (c, c), int(c * 0.82), 1)
        pygame.draw.circle(surf, (45, 45, 52), (c, c), int(c * 0.65), 1)
        pygame.draw.circle(surf, (170, 35, 45), (c, c), int(c * 0.40))
        
        mark_start = int(c * 0.25)
        mark_end = int(c * 0.58)
        pygame.draw.line(
            surf, (220, 220, 220),
            (c + mark_start, c - mark_start),
            (c + mark_end, c - mark_end),
            max(1, size // 22)
        )
        pygame.draw.circle(surf, (10, 10, 12), (c, c), max(2, size // 14))
        return surf

    def show(self, track_text, duration=None):
        self.text_surf = self.font.render(track_text, True, (240, 240, 245))
        self.timer = duration
        self.visible = True

    def hide(self):
        self.visible = False

    def update(self, dt=1/60):
        if self.visible:
            self.angle = (self.angle - 120 * dt) % 360
            self.alpha = min(230, int(self.alpha + 600 * dt))
            if self.timer is not None:
                self.timer -= dt
                if self.timer <= 0:
                    self.visible = False
        elif self.alpha > 0:
            self.alpha = max(0, int(self.alpha - 500 * dt))

    def draw(self, screen):
        if self.alpha <= 0 or not self.text_surf:
            return

        text_x = self.panel_h + self.pad // 2
        panel_w = text_x + self.text_surf.get_width() + self.pad * 2
        radius = int(self.panel_h * 0.25)

        panel = pygame.Surface((panel_w, self.panel_h), pygame.SRCALPHA)
        pygame.draw.rect(panel, (15, 15, 20, self.alpha), (0, 0, panel_w, self.panel_h), border_radius=radius)
        pygame.draw.rect(panel, (170, 35, 45, self.alpha), (0, 0, panel_w, self.panel_h), 1, border_radius=radius)

        rotated_disc = pygame.transform.rotozoom(self.disc_orig, self.angle, 1.0)
        rotated_disc.set_alpha(self.alpha)
        disc_rect = rotated_disc.get_rect(center=(self.panel_h // 2, self.panel_h // 2))
        panel.blit(rotated_disc, disc_rect)

        self.text_surf.set_alpha(self.alpha)
        text_y = (self.panel_h - self.text_surf.get_height()) // 2
        panel.blit(self.text_surf, (text_x, text_y))

        screen.blit(panel, (self.margin, self.screen_h - self.panel_h - self.margin))
