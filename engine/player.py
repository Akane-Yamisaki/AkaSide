import pygame
import config

class Player:
    def __init__(self, screen_w, screen_h, start_x_ratio=0.48, start_y_ratio=0.55):
        p_x = int(screen_w * start_x_ratio)
        p_y = int(screen_h * start_y_ratio)
        p_w = int(screen_w * 0.035)
        p_h = int(screen_h * 0.06)

        self.rect = pygame.Rect(p_x, p_y, p_w, p_h)
        self.speed = int(screen_h * 0.005) + 1
        self.color = (0, 255, 255)

        if config.player_x > 0 or config.player_y > 0:
            self.rect.center = (config.player_x, config.player_y)

    def sync_to_config(self):
        config.player_x, config.player_y = self.rect.center

    def reload_from_config(self):
        self.rect.center = (config.player_x, config.player_y)

    def check_collision(self, obstacles):
        player_mask = None
        for obs in obstacles:
            # Для обычных прямоугольников
            if isinstance(obs, pygame.Rect):
                if self.rect.colliderect(obs):
                    return True
            # Для маски наклонных полигонов
            elif isinstance(obs, pygame.mask.Mask):
                if player_mask is None:
                    player_mask = pygame.mask.Mask(self.rect.size, fill=True)
                if obs.overlap(player_mask, self.rect.topleft):
                    return True
        return False

    def move(self, obstacles):
        keys = pygame.key.get_pressed()
        move_x, move_y = 0, 0

        if keys[pygame.K_a]: move_x = -self.speed
        if keys[pygame.K_d]: move_x = self.speed
        if keys[pygame.K_w]: move_y = -self.speed
        if keys[pygame.K_s]: move_y = self.speed

        if move_x != 0:
            self.rect.x += int(move_x)
            if self.check_collision(obstacles):
                self.rect.x -= int(move_x)

        if move_y != 0:
            self.rect.y += int(move_y)
            if self.check_collision(obstacles):
                self.rect.y -= int(move_y)

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
