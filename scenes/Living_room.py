import pygame
import config
from scenes.BaseScene import Scene
from scenes.pixelate_Location import pixelate_image
from engine.player import Player

class Living_room(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        config.is_onScreen = True # not in use rn

        try:
            raw_bg = pygame.image.load('assets/Images/Locations/living_room_pixelate.png').convert()
            self.bg = pixelate_image(raw_bg, self.SCREEN_W, self.SCREEN_H, 6)
        except Exception as e:
            print(f"Ошибка загрузки пиксельного фона: {e}")
            self.bg = pygame.Surface((self.SCREEN_W, self.SCREEN_H))
            self.bg.fill((40, 20, 20))

        walls_rel = [
            # правая стена
            [(0.7437, 0.1621),
             (0.8071, 0.7995),
             (0.8477, 0.7738),
             (0.769, 0.0705)],

            # левая стена + предметы
            [(0.2505, 0.1584),
             (0.2275, 0.4551),
             (0.2637, 0.456),
             (0.2744, 0.478),
             (0.2705, 0.5046),
             (0.248, 0.5064),
             (0.2285, 0.7848),
             (0.2358, 0.7894),
             (0.2305, 0.8993), 
             (0.0977, 0.9551),
             (0.1895, 0.0256)],

            # диван
            [(0.5557, 0.3883),
             (0.6079, 0.3919),
             (0.605, 0.2271),
             (0.5527, 0.2271)],

            # второй столик на кухне
            [(0.3574, 0.7555),
             (0.4136, 0.7573),
             (0.4175, 0.4588),
             (0.3374, 0.457),
             (0.3379, 0.4789),
             (0.3413, 0.5027),
             (0.3628, 0.5055),
             (0.3584, 0.7491)],

            # нижняя стена
            [(0.0981, 0.9551),
             (0.2246, 0.9029),
             (0.5864, 0.8965),
             (0.5884, 0.9551)],

            # верхняя стена
            [(0.251, 0.1584),
             (0.189, 0.0229),
             (0.8096, 0.0256),
             (0.7681, 0.0687),
             (0.7427, 0.163)],

            # стол + стулья 💀🙏
            [(0.3345, 0.3681),
             (0.3301, 0.3361),
             (0.3345, 0.3159),
             (0.2988, 0.3233),
             (0.2896, 0.283),
             (0.291, 0.2473),
             (0.3008, 0.2729),
             (0.3223, 0.2729),
             (0.3296, 0.2582),
             (0.3364, 0.2537),
             (0.3354, 0.2015),
             (0.3579, 0.1987),
             (0.3623, 0.2546),
             (0.3687, 0.2656),
             (0.3711, 0.2756),
             (0.397, 0.272),
             (0.3989, 0.2482),
             (0.4019, 0.326),
             (0.3789, 0.326),
             (0.377, 0.3077),
             (0.3657, 0.3031),
             (0.3584, 0.3132),
             (0.3594, 0.3718)],

            # саппорт правой стены
            [(0.7686, 0.0687),
             (0.8491, 0.772),
             (0.8691, 0.7775),
             (0.8823, 0.8938),
             (0.8687, 0.8993),
             (0.8726, 0.9579),
             (0.936, 0.9542),
             (0.8105, 0.0256)],

            # ван вей лайнап выход за стенку (фикс)
            [(0.8184, 0.9158),
             (0.8271, 0.9606),
             (0.8721, 0.9588),
             (0.8687, 0.9029)]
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
            "Войти": [
                (0.8477, 0.7793),
                (0.8101, 0.7985),
                (0.8247, 0.9066),
                (0.8784, 0.8929)
            ]
        }

        auto_doors_rel = {
            'Выход в коридор':[
                (0.5889, 0.9194),
                (0.5894, 0.9606),
                (0.8271, 0.9615),
                (0.8174, 0.9193)
            ]
        }

        self.door_masks = {}
        for door_name, poly_rel in doors_rel.items():
            poly_px = [(int(self.SCREEN_W * x), int(self.SCREEN_H * y)) for x, y in poly_rel]
            pygame.draw.polygon(self.debug_surf, (0, 0, 255, 100), poly_px)
            pygame.draw.polygon(self.debug_surf, (0, 0, 255, 255), poly_px, 3)
        
            d_surf = pygame.Surface((self.SCREEN_W, self.SCREEN_H), pygame.SRCALPHA)
            pygame.draw.polygon(d_surf, (255, 255, 255, 255), poly_px)
            self.door_masks[door_name] = pygame.mask.from_surface(d_surf)

        self.auto_door_masks = {}
        for door_name, poly_rel in auto_doors_rel.items():
            poly_px = [(int(self.SCREEN_W * x), int(self.SCREEN_H * y)) for x, y in poly_rel]
            pygame.draw.polygon(self.debug_surf, (0, 255, 0, 100), poly_px)
            pygame.draw.polygon(self.debug_surf, (0, 255, 0, 255), poly_px, 3)
        
            d_surf = pygame.Surface((self.SCREEN_W, self.SCREEN_H), pygame.SRCALPHA)
            pygame.draw.polygon(d_surf, (255, 255, 255, 255), poly_px)
            self.auto_door_masks[door_name] = pygame.mask.from_surface(d_surf)

        self.active_interaction = None

        self.player = Player(self.SCREEN_W, self.SCREEN_H)

    def on_enter(self):
        self.manager.play_music('sound/Akane-House.mp3')
        self.player.rect.center = (config.player_x, config.player_y)

    def interact_with_object(self):
        pass
    
    def handle_events(self, event):
        super().handle_events(event)
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e:
                self.interact_with_object()
        
            elif event.key == pygame.K_ESCAPE:
                self.get_player_coord()
                self.manager.scene = "Saves"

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
                config.player_x, config.player_y = self.SCREEN_W * 0.5054, self.SCREEN_H * 0.109
                self.manager.scene = 'Corridor'
    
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
