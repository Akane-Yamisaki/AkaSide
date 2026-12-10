import config
import pygame
from scenes.BaseScene import Scene
from scenes.pixelate_Location import pixelate_image
from engine.player import Player

class Corridor(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        config.is_onScreen = False

        try:
            raw_bg = pygame.image.load('assets/Images/Locations/corridor_pixelate.png').convert()
            self.bg = pixelate_image(raw_bg, self.SCREEN_W, self.SCREEN_H, 6)
        except Exception as e:
            print(f"Ошибка загрузки пиксельного фона: {e}")
            self.bg = pygame.Surface((self.SCREEN_W, self.SCREEN_H))
            self.bg.fill((40, 20, 20))

        walls_rel = [
            # Нижняя стена
            [
                (0.3643, 0.9121),
                (0.6562, 0.9313),
                (0.6562, 1.0000),
                (0.3643, 1.0000)
            ],
            # Левая наклонная стена
            [
                (0.3400, 0.0000),
                (0.4150, 0.0000),
                (0.3750, 0.9200),
                (0.3400, 0.9200)
            ],
            # Правая наклонная стена
            [
                (0.5850, 0.0000),
                (0.6700, 0.0000),
                (0.6700, 0.9400),
                (0.6350, 0.9400)
            ],
            # Верхняя стена
            [
                (0.4000, 0.0000),
                (0.6000, 0.0000),
                (0.6000, 0.0300),
                (0.4000, 0.0300)
            ],
        ]

        self.debug_surf = pygame.Surface((self.SCREEN_W, self.SCREEN_H), pygame.SRCALPHA)
        mask_surf = pygame.Surface((self.SCREEN_W, self.SCREEN_H), pygame.SRCALPHA)

        for poly_rel in walls_rel:
            poly_px = [(int(self.SCREEN_W * x), int(self.SCREEN_H * y)) for x, y in poly_rel]
            
            pygame.draw.polygon(self.debug_surf, (255, 0, 0, 80), poly_px)
            pygame.draw.polygon(self.debug_surf, (255, 0, 0, 255), poly_px, 3)
            pygame.draw.polygon(mask_surf, (255, 255, 255, 255), poly_px)

        self.obstacles = [pygame.mask.from_surface(mask_surf)]

        doors_rel = {
            "Комната игрока": [  # Слева сверху
                (0.3950, 0.1300),
                (0.4150, 0.1300),
                (0.4100, 0.2800),
                (0.3900, 0.2800)
            ],
            "Комната Акане": [   # Справа сверху
                (0.5850, 0.1300),
                (0.6050, 0.1300),
                (0.6100, 0.2800),
                (0.5900, 0.2800)
            ],
            "Ванная": [          # Справа снизу
                (0.6150, 0.6200),
                (0.6350, 0.6200),
                (0.6400, 0.7800),
                (0.6200, 0.7800)
            ],
            "Выход": [           # Самая нижняя
                (0.4800, 0.9000),
                (0.5600, 0.9050),
                (0.5600, 0.9400),
                (0.4800, 0.9350)
            ],
        }

        auto_doors_rel = {
            "Дальний проход": [  # Самая верхняя часть коридора
                (0.4150, 0.0000),
                (0.5850, 0.0000),
                (0.5850, 0.0500),
                (0.4150, 0.0500)
            ]
        }

        self.door_masks = {}
        for door_name, poly_rel in doors_rel.items():
            poly_px = [(int(self.SCREEN_W * x), int(self.SCREEN_H * y)) for x, y in poly_rel]
            # Синий цвет для обычных дверей
            pygame.draw.polygon(self.debug_surf, (0, 0, 255, 100), poly_px)
            pygame.draw.polygon(self.debug_surf, (0, 0, 255, 255), poly_px, 3)

            d_surf = pygame.Surface((self.SCREEN_W, self.SCREEN_H), pygame.SRCALPHA)
            pygame.draw.polygon(d_surf, (255, 255, 255, 255), poly_px)
            self.door_masks[door_name] = pygame.mask.from_surface(d_surf)

        self.auto_door_masks = {}
        for door_name, poly_rel in auto_doors_rel.items():
            poly_px = [(int(self.SCREEN_W * x), int(self.SCREEN_H * y)) for x, y in poly_rel]
            # Зелёный цвет для автоматического перехода
            pygame.draw.polygon(self.debug_surf, (0, 255, 0, 100), poly_px)
            pygame.draw.polygon(self.debug_surf, (0, 255, 0, 255), poly_px, 3)

            d_surf = pygame.Surface((self.SCREEN_W, self.SCREEN_H), pygame.SRCALPHA)
            pygame.draw.polygon(d_surf, (255, 255, 255, 255), poly_px)
            self.auto_door_masks[door_name] = pygame.mask.from_surface(d_surf)

        self.active_interaction = None

        self.player = Player(self.SCREEN_W, self.SCREEN_H)
        self.player.rect.center = (config.player_x, config.player_y)

    def interact_with_object(self):
        if self.active_interaction == "Комната игрока":
            # (WIDTH * 0.4468, HEIGHT * 0.2683) - spawn
            pass

        elif self.active_interaction == "Комната Акане":
            config.player_x, config.player_y = int(self.SCREEN_W * 0.17), int(self.SCREEN_H * 0.55)
            self.manager.scene = "Akane_Bedroom"

        elif self.active_interaction == "Ванная":
            # (WIDTH * 0.5864, HEIGHT * 0.7097) - spawn
            pass

        elif self.active_interaction == "Выход":
            pass

    def on_enter(self):
        self.manager.play_music('sound/Akane-House.mp3')
        self.player.rect.center = (config.player_x, config.player_y)

    def handle_events(self, event):
        super().handle_events(event)
    
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e:
                self.interact_with_object()
    
            elif event.key == pygame.K_ESCAPE:
                self.get_player_coord()
                self.manager.scene = "Saves"

        # if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        #     mx, my = pygame.mouse.get_pos()
        #     w, h = self.SCREEN_W, self.SCREEN_H
                
        #     rx = round(mx / w, 4)
        #     ry = round(my / h, 4)
                
        #     print(f"Пиксели: ({mx}, {my}) | Проценты: ({rx * 100:.2f}%, {ry * 100:.2f}%) | Доли: (WIDTH * {rx}, HEIGHT * {ry})")
    
    def get_player_coord(self):
        self.player.sync_to_config()

    def reload_coordinates(self):
        self.player.reload_from_config()
    
    def update(self):
        super().update()
        self.player.move(self.obstacles)

        player_mask = pygame.mask.Mask(self.player.rect.size, fill=True)
        for door_name, door_mask in self.auto_door_masks.items():
            if door_mask.overlap(player_mask, self.player.rect.topleft):
                config.player_x, config.player_y = config.player_x + (self.SCREEN_W * 0.15), self.SCREEN_H * 0.8
                self.manager.scene = 'Living_room'
                return

        self.active_interaction = None
        check_zone = self.player.rect.inflate(80, 80)
        zone_mask = pygame.mask.Mask(check_zone.size, fill=True)

        for door_name, door_mask in self.door_masks.items():
            if door_mask.overlap(zone_mask, check_zone.topleft):
                self.active_interaction = door_name
                break

    def draw(self):
        self.screen.blit(self.bg, (0, 0))
        self.player.draw(self.screen)

        # self.screen.blit(self.debug_surf, (0, 0))

        if self.active_interaction:
            hint_text = f"[E] Взаимодействовать: {self.active_interaction}"
            hint_surf = self.font.render(hint_text, True, (255, 255, 255))
            self.screen.blit(hint_surf, (self.SCREEN_W // 2 - hint_surf.get_width() // 2, int(self.SCREEN_H * 0.75)))

        self.draw_balance()
