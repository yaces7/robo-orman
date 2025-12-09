# -*- coding: utf-8 -*-
"""
Orman Koruyuculari - Gelistirilmis Versiyon
Genc Orman Gonulluleri Birligi Macerasi
"""

import pygame
import sys
import math
import random
import json
import os
from datetime import datetime
from config import *

pygame.init()
pygame.mixer.init()

# Tam ekran degiskeni
is_fullscreen = False
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()

# Oyun renderlanacak sabit boyutlu surface
game_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))

def toggle_fullscreen():
    global screen, is_fullscreen
    is_fullscreen = not is_fullscreen
    if is_fullscreen:
        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    else:
        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
    return screen

def get_scaled_mouse_pos():
    """Olceklenmis mouse pozisyonunu dondur"""
    mouse_x, mouse_y = pygame.mouse.get_pos()
    screen_w, screen_h = screen.get_size()
    
    # Aspect ratio koruyarak olcekle
    scale = min(screen_w / SCREEN_WIDTH, screen_h / SCREEN_HEIGHT)
    scaled_w = int(SCREEN_WIDTH * scale)
    scaled_h = int(SCREEN_HEIGHT * scale)
    
    # Offset (ortalama icin)
    offset_x = (screen_w - scaled_w) // 2
    offset_y = (screen_h - scaled_h) // 2
    
    # Mouse pozisyonunu oyun koordinatlarina cevir
    game_x = int((mouse_x - offset_x) / scale)
    game_y = int((mouse_y - offset_y) / scale)
    
    # Sinirlari kontrol et
    game_x = max(0, min(SCREEN_WIDTH - 1, game_x))
    game_y = max(0, min(SCREEN_HEIGHT - 1, game_y))
    
    return (game_x, game_y)

def render_to_screen():
    """game_surface'i ekrana olcekleyerek ciz"""
    screen_w, screen_h = screen.get_size()
    
    # Aspect ratio koruyarak olcekle
    scale = min(screen_w / SCREEN_WIDTH, screen_h / SCREEN_HEIGHT)
    scaled_w = int(SCREEN_WIDTH * scale)
    scaled_h = int(SCREEN_HEIGHT * scale)
    
    # Offset (ortalama icin)
    offset_x = (screen_w - scaled_w) // 2
    offset_y = (screen_h - scaled_h) // 2
    
    # Ekrani temizle (siyah kenarlar icin)
    screen.fill(BLACK)
    
    # Olcekle ve ciz
    scaled_surface = pygame.transform.scale(game_surface, (scaled_w, scaled_h))
    screen.blit(scaled_surface, (offset_x, offset_y))

# Font yukleme
try:
    font_large = pygame.font.Font(None, 72)
    font_medium = pygame.font.Font(None, 48)
    font_small = pygame.font.Font(None, 32)
    font_tiny = pygame.font.Font(None, 24)
except:
    font_large = pygame.font.SysFont('arial', 72)
    font_medium = pygame.font.SysFont('arial', 48)
    font_small = pygame.font.SysFont('arial', 32)
    font_tiny = pygame.font.SysFont('arial', 24)


# ==================== ISTATISTIK SISTEMI ====================
class Statistics:
    def __init__(self):
        self.data = {
            "total_score": 0,
            "high_score": 0,
            "animals_rescued": 0,
            "fires_extinguished": 0,
            "items_collected": 0,
            "correct_answers": 0,
            "wrong_answers": 0,
            "levels_completed": 0,
            "perfect_levels": 0,
            "best_level_scores": {1: 0, 2: 0, 3: 0, 4: 0, 5: 0},
            "achievements": [],
            "total_playtime": 0,
            "games_played": 0,
            "max_combo": 0,
            "recycled_items": 0,
            "trashed_items": 0
        }
        self.session_start = datetime.now()
        self.load()
    
    def save(self):
        try:
            elapsed = (datetime.now() - self.session_start).seconds
            self.data["total_playtime"] += elapsed
            with open("statistics.json", "w", encoding="utf-8") as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)
        except:
            pass
    
    def load(self):
        try:
            if os.path.exists("statistics.json"):
                with open("statistics.json", "r", encoding="utf-8") as f:
                    self.data.update(json.load(f))
        except:
            pass
    
    def add_score(self, points):
        self.data["total_score"] += points
        if self.data["total_score"] > self.data["high_score"]:
            self.data["high_score"] = self.data["total_score"]
    
    def get_rank(self):
        score = self.data["high_score"]
        for rank in RANKS:
            if score >= rank["min"]:
                return rank
        return RANKS[-1]
    
    def format_playtime(self):
        total = self.data["total_playtime"]
        hours = total // 3600
        minutes = (total % 3600) // 60
        if hours > 0:
            return f"{hours}s {minutes}dk"
        return f"{minutes}dk"
    
    def reset(self):
        """Tum istatistikleri sifirla"""
        self.data = {
            "total_score": 0,
            "high_score": 0,
            "animals_rescued": 0,
            "fires_extinguished": 0,
            "items_collected": 0,
            "correct_answers": 0,
            "wrong_answers": 0,
            "levels_completed": 0,
            "perfect_levels": 0,
            "best_level_scores": {1: 0, 2: 0, 3: 0, 4: 0, 5: 0},
            "achievements": [],
            "total_playtime": 0,
            "games_played": 0,
            "max_combo": 0,
            "recycled_items": 0,
            "trashed_items": 0
        }
        self.session_start = datetime.now()
        self.save()


# ==================== PARCACIK SISTEMI ====================
class ParticleSystem:
    def __init__(self):
        self.particles = []
    
    def add_particle(self, x, y, ptype="sparkle", color=YELLOW):
        if ptype == "fire":
            for _ in range(2):
                self.particles.append({
                    'x': x + random.randint(-10, 10), 'y': y,
                    'vx': random.uniform(-1, 1), 'vy': random.uniform(-3, -1),
                    'life': random.randint(20, 40),
                    'color': random.choice([RED, ORANGE, YELLOW]),
                    'size': random.randint(3, 8), 'type': 'fire'
                })
        elif ptype == "water":
            for _ in range(3):
                self.particles.append({
                    'x': x, 'y': y,
                    'vx': random.uniform(-3, 3), 'vy': random.uniform(-1, 3),
                    'life': random.randint(15, 30), 'color': BLUE,
                    'size': random.randint(3, 6), 'type': 'water'
                })
        elif ptype == "collect":
            for _ in range(8):
                angle = random.uniform(0, math.pi * 2)
                speed = random.uniform(2, 5)
                self.particles.append({
                    'x': x, 'y': y,
                    'vx': math.cos(angle) * speed, 'vy': math.sin(angle) * speed,
                    'life': random.randint(20, 40), 'color': color,
                    'size': random.randint(4, 8), 'type': 'collect'
                })
        elif ptype == "sparkle":
            for _ in range(5):
                self.particles.append({
                    'x': x, 'y': y,
                    'vx': random.uniform(-2, 2), 'vy': random.uniform(-3, -1),
                    'life': random.randint(25, 45), 'color': color,
                    'size': random.randint(3, 6), 'type': 'sparkle'
                })
        elif ptype == "leaf":
            self.particles.append({
                'x': x, 'y': y,
                'vx': random.uniform(-1, 1), 'vy': random.uniform(0.5, 2),
                'life': random.randint(100, 200),
                'color': random.choice([GREEN, DARK_GREEN, YELLOW, ORANGE]),
                'size': random.randint(5, 10), 'type': 'leaf', 'rot': 0
            })
        elif ptype == "smoke":
            self.particles.append({
                'x': x + random.randint(-5, 5), 'y': y,
                'vx': random.uniform(-0.3, 0.3), 'vy': random.uniform(-1.5, -0.5),
                'life': random.randint(50, 100), 'color': GRAY,
                'size': random.randint(10, 20), 'type': 'smoke'
            })
        elif ptype == "combo":
            self.particles.append({
                'x': x, 'y': y, 'vx': 0, 'vy': -2,
                'life': 60, 'color': YELLOW,
                'size': 30, 'type': 'combo', 'text': color  # color = text here
            })
    
    def update(self):
        for p in self.particles[:]:
            p['x'] += p['vx']
            p['y'] += p['vy']
            p['life'] -= 1
            
            if p['type'] == 'fire':
                p['vy'] -= 0.1
                p['size'] = max(1, p['size'] - 0.15)
            elif p['type'] == 'water':
                p['vy'] += 0.15
            elif p['type'] == 'leaf':
                p['vx'] += random.uniform(-0.05, 0.05)
                p['rot'] += 0.1
            elif p['type'] == 'smoke':
                p['size'] += 0.3
            elif p['type'] == 'collect':
                p['vy'] += 0.1
            
            if p['life'] <= 0:
                self.particles.remove(p)
    
    def draw(self, surface):
        for p in self.particles:
            alpha = min(255, p['life'] * 5)
            if p['type'] == 'smoke':
                s = pygame.Surface((int(p['size']*2), int(p['size']*2)), pygame.SRCALPHA)
                pygame.draw.circle(s, (*p['color'], alpha//3), (int(p['size']), int(p['size'])), int(p['size']))
                surface.blit(s, (int(p['x'] - p['size']), int(p['y'] - p['size'])))
            elif p['type'] == 'leaf':
                pts = []
                for i in range(3):
                    angle = p['rot'] + i * 2.1
                    pts.append((int(p['x'] + math.cos(angle) * p['size']),
                               int(p['y'] + math.sin(angle) * p['size'] * 0.5)))
                pygame.draw.polygon(surface, p['color'], pts)
            elif p['type'] == 'combo':
                text = font_medium.render(p['text'], True, YELLOW)
                surface.blit(text, (int(p['x'] - text.get_width()//2), int(p['y'])))
            else:
                pygame.draw.circle(surface, p['color'], (int(p['x']), int(p['y'])), max(1, int(p['size'])))


# ==================== BUTON ====================
class Button:
    def __init__(self, x, y, width, height, text, color=GREEN, hover_color=DARK_GREEN):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.is_hovered = False
        self.enabled = True
    
    def update(self, mouse_pos):
        self.is_hovered = self.rect.collidepoint(mouse_pos) and self.enabled
    
    def draw(self, surface):
        shadow = self.rect.copy()
        shadow.y += 4
        pygame.draw.rect(surface, (0, 0, 0, 100), shadow, border_radius=12)
        
        color = self.hover_color if self.is_hovered else self.color
        if not self.enabled:
            color = GRAY
        pygame.draw.rect(surface, color, self.rect, border_radius=12)
        
        text_surface = font_small.render(self.text, True, WHITE)
        surface.blit(text_surface, (self.rect.centerx - text_surface.get_width()//2,
                                    self.rect.centery - text_surface.get_height()//2))
    
    def is_clicked(self, event):
        if not self.enabled:
            return False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.is_hovered
        return False


# ==================== OYUNCU ====================
class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 50
        self.height = 70
        self.speed = 4
        self.direction = 1
        self.anim_frame = 0
        self.is_moving = False
        self.inventory = []  # {"type": "glass/cigarette/trash", "item": ref}
        self.max_inventory = 3
        self.collecting = False
        self.collect_timer = 0
        self.collect_target = None
        self.action_cooldown = 0
    
    def update(self, keys):
        self.is_moving = False
        
        if self.collecting:
            self.collect_timer -= 1
            if self.collect_timer <= 0:
                self.collecting = False
            return
        
        if self.action_cooldown > 0:
            self.action_cooldown -= 1
        
        speed = self.speed
        if keys[pygame.K_LSHIFT]:
            speed = self.speed * 1.5
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= speed
            self.direction = -1
            self.is_moving = True
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += speed
            self.direction = 1
            self.is_moving = True
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.y -= speed
            self.is_moving = True
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.y += speed
            self.is_moving = True
        
        self.x = max(0, min(SCREEN_WIDTH - self.width, self.x))
        self.y = max(180, min(SCREEN_HEIGHT - self.height - 30, self.y))
        
        if self.is_moving:
            self.anim_frame = (self.anim_frame + 0.25) % 4
    
    def start_collect(self, target):
        if len(self.inventory) >= self.max_inventory:
            return False
        self.collecting = True
        self.collect_timer = 20
        self.collect_target = target
        return True
    
    def can_interact(self):
        return self.action_cooldown <= 0 and not self.collecting
    
    def draw(self, surface):
        # Golge
        pygame.draw.ellipse(surface, (0, 0, 0, 80), 
                           (self.x + 5, self.y + self.height - 5, self.width - 10, 12))
        
        # Toplama animasyonu
        if self.collecting:
            bob = math.sin(self.collect_timer * 0.5) * 5
            pygame.draw.arc(surface, YELLOW, 
                          (self.x - 10, self.y - 10 + bob, self.width + 20, self.height + 20),
                          0, math.pi * 2 * (1 - self.collect_timer / 20), 4)
        
        # Bacaklar
        leg_offset = math.sin(self.anim_frame * math.pi) * 8 if self.is_moving else 0
        pygame.draw.rect(surface, (50, 50, 50), (self.x + 15, self.y + 52, 8, 20 + leg_offset), border_radius=3)
        pygame.draw.rect(surface, (50, 50, 50), (self.x + self.width - 23, self.y + 52, 8, 20 - leg_offset), border_radius=3)
        
        # Vucut
        body_color = (70, 140, 70)
        pygame.draw.ellipse(surface, body_color, (self.x + 8, self.y + 22, self.width - 16, 35))
        
        # Yelek detayi
        pygame.draw.line(surface, DARK_GREEN, (self.x + self.width//2, self.y + 25), 
                        (self.x + self.width//2, self.y + 55), 3)
        
        # Kafa
        pygame.draw.circle(surface, (255, 218, 185), (self.x + self.width // 2, self.y + 14), 16)
        
        # Sac
        pygame.draw.arc(surface, (101, 67, 33), (self.x + self.width // 2 - 16, self.y - 4, 32, 24), 0, math.pi, 5)
        
        # Gozler
        eye_x = self.x + self.width // 2 + (4 * self.direction)
        pygame.draw.circle(surface, WHITE, (eye_x - 5, self.y + 11), 4)
        pygame.draw.circle(surface, WHITE, (eye_x + 5, self.y + 11), 4)
        pygame.draw.circle(surface, BLACK, (eye_x - 5 + self.direction, self.y + 11), 2)
        pygame.draw.circle(surface, BLACK, (eye_x + 5 + self.direction, self.y + 11), 2)
        
        # Agiz
        if self.collecting:
            pygame.draw.ellipse(surface, BLACK, (self.x + self.width//2 - 4, self.y + 18, 8, 6))
        else:
            pygame.draw.arc(surface, BLACK, (self.x + self.width//2 - 6, self.y + 16, 12, 8), 0.2, math.pi - 0.2, 2)
        
        # Canta
        pygame.draw.rect(surface, BROWN, (self.x + self.width - 3, self.y + 28, 14, 18), border_radius=4)
        pygame.draw.rect(surface, DARK_BROWN, (self.x + self.width, self.y + 32, 8, 2))
        
        # Envanter gostergesi
        for i, item in enumerate(self.inventory):
            ix = self.x - 25 + i * 18
            iy = self.y - 5
            if item["type"] == "glass":
                pygame.draw.rect(surface, (200, 230, 255), (ix, iy, 12, 16), border_radius=2)
            elif item["type"] == "cigarette":
                pygame.draw.rect(surface, (255, 200, 150), (ix, iy, 14, 5), border_radius=1)
            else:
                pygame.draw.rect(surface, GRAY, (ix, iy, 10, 10), border_radius=2)
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)


# ==================== TOPLANABILIR NESNE ====================
class Collectible:
    def __init__(self, x, y, item_type="glass"):
        self.x = x
        self.y = y
        self.item_type = item_type  # glass, cigarette, trash
        self.collected = False
        self.hover_offset = random.uniform(0, math.pi * 2)
        self.size = 35
        self.highlight = False
        self.pickup_anim = 0
    
    def update(self):
        self.hover_offset += 0.06
        if self.pickup_anim > 0:
            self.pickup_anim -= 1
    
    def draw(self, surface):
        if self.collected:
            return
        
        y_off = math.sin(self.hover_offset) * 4
        
        # Highlight (yakinsa)
        if self.highlight:
            glow_size = self.size + 15 + math.sin(self.hover_offset * 2) * 5
            glow = pygame.Surface((int(glow_size * 2), int(glow_size * 2)), pygame.SRCALPHA)
            pygame.draw.circle(glow, (255, 255, 100, 60), (int(glow_size), int(glow_size)), int(glow_size))
            surface.blit(glow, (self.x - glow_size + self.size//2, self.y - glow_size + self.size//2 + y_off))
            
            # E tusu gostergesi
            e_bg = pygame.Rect(self.x + self.size//2 - 12, self.y - 30 + y_off, 24, 24)
            pygame.draw.rect(surface, (0, 0, 0, 200), e_bg, border_radius=5)
            pygame.draw.rect(surface, YELLOW, e_bg, 2, border_radius=5)
            e_text = font_tiny.render("E", True, YELLOW)
            surface.blit(e_text, (e_bg.centerx - e_text.get_width()//2, e_bg.centery - e_text.get_height()//2))
        
        # Pickup animasyonu
        scale = 1.0
        if self.pickup_anim > 0:
            scale = 1 + (self.pickup_anim / 10) * 0.3
        
        cx = self.x + self.size // 2
        cy = self.y + self.size // 2 + y_off
        
        if self.item_type == "glass":
            # Cam sise - daha detayli
            w = int(22 * scale)
            h = int(30 * scale)
            # Sise govdesi
            pygame.draw.polygon(surface, (180, 220, 255), [
                (cx - w//4, cy - h//2),
                (cx + w//4, cy - h//2),
                (cx + w//3, cy - h//4),
                (cx + w//2, cy + h//3),
                (cx + w//3, cy + h//2),
                (cx - w//3, cy + h//2),
                (cx - w//2, cy + h//3),
                (cx - w//3, cy - h//4)
            ])
            # Boyun
            pygame.draw.rect(surface, (200, 235, 255), (cx - w//6, cy - h//2 - 8, w//3, 10), border_radius=2)
            # Parlaklik
            pygame.draw.line(surface, WHITE, (cx - w//4, cy - h//3), (cx - w//4, cy + h//4), 2)
            # Kirik efekti
            pygame.draw.line(surface, (150, 200, 255), (cx + w//6, cy), (cx + w//3, cy + h//4), 2)
        
        elif self.item_type == "cigarette":
            # Sigara izmariti - daha detayli
            w = int(28 * scale)
            h = int(8 * scale)
            # Ana govde
            pygame.draw.rect(surface, (255, 250, 240), (cx - w//2, cy - h//2, w, h), border_radius=2)
            # Filtre
            pygame.draw.rect(surface, (255, 180, 130), (cx - w//2, cy - h//2, w//4, h), border_radius=2)
            # Yanmis uc
            pygame.draw.rect(surface, (80, 80, 80), (cx + w//2 - 5, cy - h//2, 5, h), border_radius=1)
            # Kul
            pygame.draw.circle(surface, (60, 60, 60), (cx + w//2 + 3, cy), 4)
            # Duman
            if random.random() < 0.3:
                pygame.draw.circle(surface, (200, 200, 200, 100), (cx + w//2 + random.randint(0, 10), cy - random.randint(5, 15)), 3)
        
        else:  # trash
            # Cop - plastik poset
            w = int(24 * scale)
            h = int(20 * scale)
            pygame.draw.ellipse(surface, (180, 180, 180), (cx - w//2, cy - h//2, w, h))
            pygame.draw.ellipse(surface, (150, 150, 150), (cx - w//2 + 3, cy - h//2 + 3, w - 6, h - 6))
            # Burusuk cizgiler
            pygame.draw.arc(surface, (120, 120, 120), (cx - w//3, cy - h//3, w//2, h//2), 0, 2, 1)
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)


# ==================== HAYVAN ====================
class Animal:
    def __init__(self, x, y, animal_type="rabbit"):
        self.x = x
        self.y = y
        self.animal_type = animal_type
        self.rescued = False
        self.scared = True
        self.anim_frame = 0
        self.direction = random.choice([-1, 1])
        self.move_timer = 0
        self.highlight = False
        self.rescue_anim = 0
        
        sizes = {"rabbit": (40, 35), "squirrel": (35, 40), "turtle": (45, 30)}
        self.width, self.height = sizes.get(animal_type, (35, 35))
    
    def update(self):
        self.anim_frame += 0.12
        self.move_timer += 1
        
        if self.rescue_anim > 0:
            self.rescue_anim -= 1
            if self.rescue_anim <= 0:
                self.rescued = True
        
        if self.scared and not self.rescued and self.rescue_anim == 0:
            if self.move_timer % 50 < 25:
                self.x += self.direction * 1.5
                if self.x < 50 or self.x > SCREEN_WIDTH - 100:
                    self.direction *= -1
    
    def start_rescue(self):
        self.rescue_anim = 40
        self.scared = False
    
    def draw(self, surface):
        if self.rescued:
            return
        
        bounce = abs(math.sin(self.anim_frame)) * 4 if self.scared else 0
        
        # Kurtarma animasyonu
        if self.rescue_anim > 0:
            scale = 1 + (40 - self.rescue_anim) / 40 * 0.5
            alpha = int(255 * (self.rescue_anim / 40))
            # Kalp efekti
            heart_y = self.y - 30 - (40 - self.rescue_anim)
            pygame.draw.polygon(surface, (255, 100, 100), [
                (self.x + self.width//2, heart_y + 10),
                (self.x + self.width//2 - 8, heart_y),
                (self.x + self.width//2, heart_y + 5),
                (self.x + self.width//2 + 8, heart_y)
            ])
        
        # Highlight
        if self.highlight and self.rescue_anim == 0:
            glow = pygame.Surface((self.width + 30, self.height + 30), pygame.SRCALPHA)
            pygame.draw.ellipse(glow, (255, 200, 100, 80), (0, 0, self.width + 30, self.height + 30))
            surface.blit(glow, (self.x - 15, self.y - 15 - bounce))
            
            # E tusu
            e_bg = pygame.Rect(self.x + self.width//2 - 12, self.y - 35 - bounce, 24, 24)
            pygame.draw.rect(surface, (0, 0, 0, 200), e_bg, border_radius=5)
            pygame.draw.rect(surface, YELLOW, e_bg, 2, border_radius=5)
            e_text = font_tiny.render("E", True, YELLOW)
            surface.blit(e_text, (e_bg.centerx - e_text.get_width()//2, e_bg.centery - e_text.get_height()//2))
        
        if self.animal_type == "rabbit":
            # Tavsan - daha detayli
            # Govde
            pygame.draw.ellipse(surface, (240, 240, 240), (self.x, self.y + 12 - bounce, self.width, self.height - 12))
            pygame.draw.ellipse(surface, (250, 250, 250), (self.x + 5, self.y + 15 - bounce, self.width - 10, self.height - 18))
            # Kafa
            pygame.draw.circle(surface, (245, 245, 245), (self.x + self.width//2, self.y + 8 - bounce), 14)
            # Kulaklar
            pygame.draw.ellipse(surface, (255, 220, 220), (self.x + 8, self.y - 18 - bounce, 8, 22))
            pygame.draw.ellipse(surface, (255, 220, 220), (self.x + self.width - 16, self.y - 18 - bounce, 8, 22))
            pygame.draw.ellipse(surface, (255, 180, 180), (self.x + 10, self.y - 14 - bounce, 4, 14))
            pygame.draw.ellipse(surface, (255, 180, 180), (self.x + self.width - 14, self.y - 14 - bounce, 4, 14))
            # Gozler
            pygame.draw.circle(surface, BLACK, (self.x + self.width//2 - 5, self.y + 5 - bounce), 3)
            pygame.draw.circle(surface, BLACK, (self.x + self.width//2 + 5, self.y + 5 - bounce), 3)
            pygame.draw.circle(surface, WHITE, (self.x + self.width//2 - 4, self.y + 4 - bounce), 1)
            pygame.draw.circle(surface, WHITE, (self.x + self.width//2 + 6, self.y + 4 - bounce), 1)
            # Burun
            pygame.draw.ellipse(surface, (255, 180, 180), (self.x + self.width//2 - 3, self.y + 10 - bounce, 6, 4))
            # Kuyruk
            pygame.draw.circle(surface, WHITE, (self.x + self.width - 5, self.y + self.height - 10 - bounce), 6)
        
        elif self.animal_type == "squirrel":
            # Sincap
            # Govde
            pygame.draw.ellipse(surface, (180, 120, 60), (self.x + 5, self.y + 18 - bounce, self.width - 10, self.height - 18))
            # Kafa
            pygame.draw.circle(surface, (190, 130, 70), (self.x + self.width//2, self.y + 12 - bounce), 12)
            # Kulaklar
            pygame.draw.polygon(surface, (170, 110, 50), [
                (self.x + 8, self.y + 5 - bounce),
                (self.x + 5, self.y - 8 - bounce),
                (self.x + 15, self.y + 2 - bounce)
            ])
            pygame.draw.polygon(surface, (170, 110, 50), [
                (self.x + self.width - 8, self.y + 5 - bounce),
                (self.x + self.width - 5, self.y - 8 - bounce),
                (self.x + self.width - 15, self.y + 2 - bounce)
            ])
            # Kuyruk - kabarik
            for i in range(5):
                ty = self.y + 5 + i * 6 - bounce
                tx = self.x + self.width - 5 + math.sin(self.anim_frame + i * 0.5) * 3
                pygame.draw.circle(surface, (160, 100, 40), (int(tx), int(ty)), 8 - i)
            # Gozler
            pygame.draw.circle(surface, BLACK, (self.x + self.width//2 - 4, self.y + 10 - bounce), 3)
            pygame.draw.circle(surface, BLACK, (self.x + self.width//2 + 4, self.y + 10 - bounce), 3)
            # Burun
            pygame.draw.circle(surface, (100, 60, 30), (self.x + self.width//2, self.y + 16 - bounce), 2)
        
        elif self.animal_type == "turtle":
            # Kaplumbaga
            # Kabuk
            pygame.draw.ellipse(surface, (80, 120, 60), (self.x + 5, self.y + 5, self.width - 10, self.height - 5))
            # Kabuk deseni
            pygame.draw.ellipse(surface, (60, 100, 40), (self.x + 12, self.y + 8, self.width - 24, self.height - 14))
            pygame.draw.line(surface, (50, 90, 35), (self.x + self.width//2, self.y + 8), (self.x + self.width//2, self.y + self.height - 6), 2)
            pygame.draw.line(surface, (50, 90, 35), (self.x + 12, self.y + self.height//2), (self.x + self.width - 12, self.y + self.height//2), 2)
            # Kafa
            pygame.draw.circle(surface, (100, 140, 80), (self.x + self.width - 2, self.y + self.height//2), 8)
            # Goz
            pygame.draw.circle(surface, BLACK, (self.x + self.width + 2, self.y + self.height//2 - 2), 2)
            # Bacaklar
            pygame.draw.ellipse(surface, (90, 130, 70), (self.x, self.y + 8, 10, 8))
            pygame.draw.ellipse(surface, (90, 130, 70), (self.x, self.y + self.height - 12, 10, 8))
            pygame.draw.ellipse(surface, (90, 130, 70), (self.x + self.width - 15, self.y + self.height - 8, 8, 6))
        
        # Korku gostergesi
        if self.scared and self.rescue_anim == 0:
            # Titreme efekti
            shake = random.randint(-1, 1) if self.move_timer % 5 == 0 else 0
            # Unlem isareti
            pygame.draw.polygon(surface, YELLOW, [
                (self.x + self.width//2 + shake, self.y - 28 - bounce),
                (self.x + self.width//2 - 6 + shake, self.y - 15 - bounce),
                (self.x + self.width//2 + 6 + shake, self.y - 15 - bounce)
            ])
            pygame.draw.circle(surface, YELLOW, (self.x + self.width//2 + shake, self.y - 10 - bounce), 3)
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)


# ==================== YANGIN ====================
class Fire:
    def __init__(self, x, y, size=60):
        self.x = x
        self.y = y
        self.size = size
        self.intensity = 100
        self.anim_frame = 0
        self.extinguished = False
        self.particles = ParticleSystem()
        self.smoke_timer = 0
    
    def update(self):
        self.anim_frame += 0.25
        if not self.extinguished and self.intensity > 0:
            if random.random() < 0.4:
                self.particles.add_particle(self.x + self.size//2 + random.randint(-10, 10),
                                           self.y + self.size//2, "fire")
        elif self.extinguished:
            self.smoke_timer += 1
            if self.smoke_timer < 60 and random.random() < 0.2:
                self.particles.add_particle(self.x + self.size//2, self.y, "smoke")
        self.particles.update()
    
    def extinguish(self, amount=3):
        self.intensity -= amount
        if self.intensity <= 0:
            self.intensity = 0
            self.extinguished = True
            return True
        return False
    
    def draw(self, surface):
        if self.extinguished:
            # Yanmis alan
            pygame.draw.ellipse(surface, (40, 30, 20), (self.x - 5, self.y + self.size - 15, self.size + 10, 20))
            self.particles.draw(surface)
            return
        
        intensity_scale = self.intensity / 100
        
        # Yangin alani (zemin)
        pygame.draw.ellipse(surface, (60, 30, 10), (self.x - 5, self.y + self.size - 10, self.size + 10, 15))
        
        # Ates katmanlari
        for i in range(4):
            offset = math.sin(self.anim_frame + i * 0.8) * 6
            layer_size = int((self.size - i * 12) * intensity_scale)
            if layer_size > 5:
                colors = [(200, 50, 0), (255, 100, 0), (255, 180, 0), (255, 255, 100)]
                lx = self.x + i * 6 + offset
                ly = self.y + i * 8 - layer_size // 3
                pygame.draw.ellipse(surface, colors[i], (lx, ly, layer_size, int(layer_size * 1.4)))
        
        # Kivilcimlar
        if random.random() < 0.3:
            sx = self.x + self.size//2 + random.randint(-15, 15)
            sy = self.y + random.randint(-20, 10)
            pygame.draw.circle(surface, YELLOW, (sx, sy), random.randint(1, 3))
        
        self.particles.draw(surface)
        
        # Intensity bar
        bar_w = 50
        bar_h = 8
        bar_x = self.x + self.size//2 - bar_w//2
        bar_y = self.y - 20
        pygame.draw.rect(surface, (60, 60, 60), (bar_x - 2, bar_y - 2, bar_w + 4, bar_h + 4), border_radius=4)
        pygame.draw.rect(surface, (40, 40, 40), (bar_x, bar_y, bar_w, bar_h), border_radius=3)
        
        # Renk gecisi
        if intensity_scale > 0.6:
            bar_color = RED
        elif intensity_scale > 0.3:
            bar_color = ORANGE
        else:
            bar_color = YELLOW
        pygame.draw.rect(surface, bar_color, (bar_x, bar_y, int(bar_w * intensity_scale), bar_h), border_radius=3)
        
        # Yuzde
        pct_text = font_tiny.render(f"{int(self.intensity)}%", True, WHITE)
        surface.blit(pct_text, (bar_x + bar_w//2 - pct_text.get_width()//2, bar_y - 18))
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)


# ==================== GERI DONUSUM & COP KUTUSU ====================
class RecycleBin:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 55
        self.height = 75
        self.items_deposited = 0
        self.animation = 0
        self.highlight = False
        self.bin_type = "recycle"  # recycle
        self.accepted_types = ["glass"]  # Sadece cam kabul eder
    
    def update(self):
        if self.animation > 0:
            self.animation -= 1
    
    def can_accept(self, item_type):
        return item_type in self.accepted_types
    
    def deposit(self):
        self.items_deposited += 1
        self.animation = 25
    
    def draw(self, surface):
        # Golge
        pygame.draw.ellipse(surface, (0, 0, 0, 60), (self.x + 3, self.y + self.height - 8, self.width - 6, 12))
        
        # Animasyon
        scale = 1 + (self.animation / 80)
        shake = math.sin(self.animation * 0.5) * 3 if self.animation > 0 else 0
        
        bx = self.x + shake - (scale - 1) * self.width / 2
        by = self.y - (scale - 1) * self.height / 2
        bw = self.width * scale
        bh = self.height * scale
        
        # Kutu govdesi - Yesil (geri donusum)
        pygame.draw.rect(surface, (0, 150, 0), (bx, by + 15, bw, bh - 15), border_radius=5)
        pygame.draw.rect(surface, (0, 120, 0), (bx + 3, by + 18, bw - 6, bh - 21), border_radius=3)
        
        # Kapak
        pygame.draw.rect(surface, (0, 130, 0), (bx - 3, by + 10, bw + 6, 12), border_radius=3)
        
        # Geri donusum sembolu
        cx = bx + bw // 2
        cy = by + bh // 2 + 5
        # Uc ok
        for angle in [0, 120, 240]:
            rad = math.radians(angle - 90)
            ax = cx + math.cos(rad) * 12
            ay = cy + math.sin(rad) * 12
            rad2 = math.radians(angle + 30)
            ax2 = cx + math.cos(rad2) * 12
            ay2 = cy + math.sin(rad2) * 12
            pygame.draw.line(surface, WHITE, (ax, ay), (ax2, ay2), 3)
            # Ok ucu
            pygame.draw.polygon(surface, WHITE, [
                (ax2, ay2),
                (ax2 + math.cos(rad2 + 2.5) * 6, ay2 + math.sin(rad2 + 2.5) * 6),
                (ax2 + math.cos(rad2 - 0.5) * 6, ay2 + math.sin(rad2 - 0.5) * 6)
            ])
        
        # Etiket
        label = font_tiny.render("CAM", True, WHITE)
        surface.blit(label, (bx + bw//2 - label.get_width()//2, by + bh - 20))
        
        # Highlight
        if self.highlight:
            pygame.draw.rect(surface, YELLOW, (bx - 3, by + 7, bw + 6, bh - 4), 3, border_radius=5)
            # E tusu
            e_bg = pygame.Rect(bx + bw//2 - 12, by - 25, 24, 24)
            pygame.draw.rect(surface, (0, 0, 0, 200), e_bg, border_radius=5)
            pygame.draw.rect(surface, YELLOW, e_bg, 2, border_radius=5)
            e_text = font_tiny.render("E", True, YELLOW)
            surface.blit(e_text, (e_bg.centerx - e_text.get_width()//2, e_bg.centery - e_text.get_height()//2))
        
        # Sayac
        count_bg = pygame.Rect(bx + bw - 20, by + 5, 25, 20)
        pygame.draw.rect(surface, WHITE, count_bg, border_radius=10)
        count_text = font_tiny.render(str(self.items_deposited), True, DARK_GREEN)
        surface.blit(count_text, (count_bg.centerx - count_text.get_width()//2, count_bg.centery - count_text.get_height()//2))
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)


class TrashBin:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 55
        self.height = 75
        self.items_deposited = 0
        self.animation = 0
        self.highlight = False
        self.accepted_types = ["cigarette", "trash"]  # Sigara ve cop kabul eder
    
    def update(self):
        if self.animation > 0:
            self.animation -= 1
    
    def can_accept(self, item_type):
        return item_type in self.accepted_types
    
    def deposit(self):
        self.items_deposited += 1
        self.animation = 25
    
    def draw(self, surface):
        # Golge
        pygame.draw.ellipse(surface, (0, 0, 0, 60), (self.x + 3, self.y + self.height - 8, self.width - 6, 12))
        
        scale = 1 + (self.animation / 80)
        shake = math.sin(self.animation * 0.5) * 3 if self.animation > 0 else 0
        
        bx = self.x + shake - (scale - 1) * self.width / 2
        by = self.y - (scale - 1) * self.height / 2
        bw = self.width * scale
        bh = self.height * scale
        
        # Kutu govdesi - Gri (cop)
        pygame.draw.rect(surface, (100, 100, 100), (bx, by + 15, bw, bh - 15), border_radius=5)
        pygame.draw.rect(surface, (80, 80, 80), (bx + 3, by + 18, bw - 6, bh - 21), border_radius=3)
        
        # Kapak
        pygame.draw.rect(surface, (90, 90, 90), (bx - 3, by + 10, bw + 6, 12), border_radius=3)
        
        # Cop sembolu (X)
        cx = bx + bw // 2
        cy = by + bh // 2 + 5
        pygame.draw.line(surface, WHITE, (cx - 10, cy - 10), (cx + 10, cy + 10), 4)
        pygame.draw.line(surface, WHITE, (cx + 10, cy - 10), (cx - 10, cy + 10), 4)
        
        # Etiket
        label = font_tiny.render("COP", True, WHITE)
        surface.blit(label, (bx + bw//2 - label.get_width()//2, by + bh - 20))
        
        # Highlight
        if self.highlight:
            pygame.draw.rect(surface, YELLOW, (bx - 3, by + 7, bw + 6, bh - 4), 3, border_radius=5)
            e_bg = pygame.Rect(bx + bw//2 - 12, by - 25, 24, 24)
            pygame.draw.rect(surface, (0, 0, 0, 200), e_bg, border_radius=5)
            pygame.draw.rect(surface, YELLOW, e_bg, 2, border_radius=5)
            e_text = font_tiny.render("E", True, YELLOW)
            surface.blit(e_text, (e_bg.centerx - e_text.get_width()//2, e_bg.centery - e_text.get_height()//2))
        
        # Sayac
        count_bg = pygame.Rect(bx + bw - 20, by + 5, 25, 20)
        pygame.draw.rect(surface, WHITE, count_bg, border_radius=10)
        count_text = font_tiny.render(str(self.items_deposited), True, DARK_GRAY)
        surface.blit(count_text, (count_bg.centerx - count_text.get_width()//2, count_bg.centery - count_text.get_height()//2))
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)


# ==================== NPC ====================
class NPC:
    """Orman Koruyucu Robot - ECO-BOT"""
    def __init__(self, x, y, name="ECO-BOT"):
        self.x = x
        self.y = y
        self.name = name
        self.width = 55
        self.height = 85
        self.anim_frame = 0
        self.dialogue_index = 0
        self.highlight = False
        self.talked_count = 0
        self.eye_blink = 0
        self.antenna_wave = 0
    
    def update(self):
        self.anim_frame += 0.08
        self.antenna_wave += 0.15
        # Goz kirpma
        if random.random() < 0.005:
            self.eye_blink = 10
        if self.eye_blink > 0:
            self.eye_blink -= 1
    
    def draw(self, surface):
        hover = math.sin(self.anim_frame) * 3  # Robot hafifce yukari asagi hareket eder
        
        # Golge (havada suzdugu icin daha kucuk)
        shadow_size = 30 + math.sin(self.anim_frame) * 5
        pygame.draw.ellipse(surface, (0, 0, 0, 40), 
                           (self.x + self.width//2 - shadow_size//2, self.y + self.height + 5, shadow_size, 10))
        
        # Hover efekti - mavi isik
        glow_intensity = int(100 + math.sin(self.anim_frame * 2) * 50)
        pygame.draw.ellipse(surface, (0, glow_intensity, 255, 50), 
                           (self.x + 10, self.y + self.height - 15 + hover, self.width - 20, 20))
        
        # Bacaklar - robot bacaklar (teleskopik)
        leg_color = (80, 80, 90)
        joint_color = (60, 60, 70)
        # Sol bacak
        pygame.draw.rect(surface, leg_color, (self.x + 15, self.y + 55 + hover, 8, 25), border_radius=2)
        pygame.draw.circle(surface, joint_color, (self.x + 19, int(self.y + 55 + hover)), 5)
        pygame.draw.circle(surface, joint_color, (self.x + 19, int(self.y + 75 + hover)), 6)
        # Sag bacak
        pygame.draw.rect(surface, leg_color, (self.x + 32, self.y + 55 + hover, 8, 25), border_radius=2)
        pygame.draw.circle(surface, joint_color, (self.x + 36, int(self.y + 55 + hover)), 5)
        pygame.draw.circle(surface, joint_color, (self.x + 36, int(self.y + 75 + hover)), 6)
        
        # Govde - metal kasa
        body_color = (70, 130, 70)  # Yesil metal
        pygame.draw.rect(surface, (50, 50, 55), (self.x + 8, self.y + 25 + hover, self.width - 16, 35), border_radius=8)
        pygame.draw.rect(surface, body_color, (self.x + 10, self.y + 27 + hover, self.width - 20, 31), border_radius=6)
        
        # Govde detaylari - LED'ler
        for i in range(3):
            led_color = (0, 255, 100) if (self.anim_frame * 2 + i) % 3 < 1.5 else (0, 100, 50)
            pygame.draw.circle(surface, led_color, (self.x + 18 + i * 10, int(self.y + 52 + hover)), 3)
        
        # Gunes paneli (sirt)
        pygame.draw.rect(surface, (30, 30, 80), (self.x + 15, self.y + 30 + hover, 25, 8), border_radius=2)
        pygame.draw.rect(surface, (50, 50, 150), (self.x + 16, self.y + 31 + hover, 23, 6), border_radius=1)
        
        # Kollar - robot kollar
        arm_angle = math.sin(self.anim_frame * 1.5) * 5
        # Sol kol
        pygame.draw.rect(surface, (60, 60, 70), (self.x + 2, self.y + 30 + hover + arm_angle, 10, 20), border_radius=3)
        pygame.draw.circle(surface, (80, 80, 90), (self.x + 7, int(self.y + 50 + hover + arm_angle)), 6)
        # Sag kol
        pygame.draw.rect(surface, (60, 60, 70), (self.x + self.width - 12, self.y + 30 + hover - arm_angle, 10, 20), border_radius=3)
        pygame.draw.circle(surface, (80, 80, 90), (self.x + self.width - 7, int(self.y + 50 + hover - arm_angle)), 6)
        
        # Kafa - robot kafa
        head_color = (90, 90, 100)
        pygame.draw.rect(surface, (50, 50, 55), (self.x + 10, self.y + 2 + hover, 35, 28), border_radius=8)
        pygame.draw.rect(surface, head_color, (self.x + 12, self.y + 4 + hover, 31, 24), border_radius=6)
        
        # Anten
        antenna_sway = math.sin(self.antenna_wave) * 3
        pygame.draw.line(surface, (100, 100, 110), 
                        (self.x + self.width//2, self.y + 2 + hover),
                        (self.x + self.width//2 + antenna_sway, self.y - 15 + hover), 3)
        # Anten topu - yanip sonen
        antenna_color = (255, 50, 50) if math.sin(self.anim_frame * 4) > 0 else (100, 20, 20)
        pygame.draw.circle(surface, antenna_color, (int(self.x + self.width//2 + antenna_sway), int(self.y - 15 + hover)), 5)
        pygame.draw.circle(surface, (255, 100, 100), (int(self.x + self.width//2 + antenna_sway), int(self.y - 15 + hover)), 3)
        
        # Yuz ekrani
        screen_color = (20, 40, 20)
        pygame.draw.rect(surface, screen_color, (self.x + 15, self.y + 8 + hover, 25, 14), border_radius=3)
        
        # Gozler - LED gozler
        if self.eye_blink > 0:
            # Kirpma - cizgi
            pygame.draw.line(surface, (0, 255, 100), (self.x + 19, int(self.y + 15 + hover)), (self.x + 25, int(self.y + 15 + hover)), 2)
            pygame.draw.line(surface, (0, 255, 100), (self.x + 30, int(self.y + 15 + hover)), (self.x + 36, int(self.y + 15 + hover)), 2)
        else:
            # Normal gozler - parlayan
            eye_glow = int(200 + math.sin(self.anim_frame * 3) * 55)
            pygame.draw.circle(surface, (0, eye_glow, 100), (self.x + 22, int(self.y + 15 + hover)), 4)
            pygame.draw.circle(surface, (0, eye_glow, 100), (self.x + 33, int(self.y + 15 + hover)), 4)
            pygame.draw.circle(surface, (150, 255, 150), (self.x + 22, int(self.y + 14 + hover)), 2)
            pygame.draw.circle(surface, (150, 255, 150), (self.x + 33, int(self.y + 14 + hover)), 2)
        
        # Agiz - LED cizgi
        mouth_width = 12 + int(math.sin(self.anim_frame * 2) * 3)
        pygame.draw.line(surface, (0, 200, 100), 
                        (self.x + self.width//2 - mouth_width//2, int(self.y + 20 + hover)),
                        (self.x + self.width//2 + mouth_width//2, int(self.y + 20 + hover)), 2)
        
        # Kulaklar - sensor
        pygame.draw.rect(surface, (60, 60, 70), (self.x + 5, self.y + 8 + hover, 6, 12), border_radius=2)
        pygame.draw.rect(surface, (60, 60, 70), (self.x + self.width - 11, self.y + 8 + hover, 6, 12), border_radius=2)
        
        # Isim etiketi - dijital gorunum
        name_bg = pygame.Rect(self.x - 20, self.y - 45, self.width + 40, 24)
        pygame.draw.rect(surface, (0, 40, 0), name_bg, border_radius=12)
        pygame.draw.rect(surface, (0, 200, 100), name_bg, 2, border_radius=12)
        name_text = font_tiny.render(self.name, True, (0, 255, 100))
        surface.blit(name_text, (name_bg.centerx - name_text.get_width()//2, name_bg.centery - name_text.get_height()//2))
        
        # Highlight
        if self.highlight:
            # E tusu
            e_bg = pygame.Rect(self.x + self.width//2 - 15, self.y - 75, 30, 28)
            pygame.draw.rect(surface, (0, 30, 0), e_bg, border_radius=8)
            pygame.draw.rect(surface, (0, 255, 100), e_bg, 2, border_radius=8)
            e_text = font_small.render("E", True, (0, 255, 100))
            surface.blit(e_text, (e_bg.centerx - e_text.get_width()//2, e_bg.centery - e_text.get_height()//2))
            
            # Sinyal dalgalari
            for i in range(3):
                wave_size = 10 + i * 8 + math.sin(self.anim_frame * 3 + i) * 3
                alpha = 150 - i * 40
                pygame.draw.arc(surface, (0, 255, 100), 
                              (self.x + self.width + 5, self.y - 20 + i * 5, wave_size, wave_size),
                              -0.5, 0.5, 2)
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)


# ==================== DEDEKTIF ROBOT ====================
class ClueSpot:
    """Ipucu noktasi - Dedektif robotun inceledigi yerler"""
    def __init__(self, x, y, clue_type="question"):
        self.x = x
        self.y = y
        self.clue_type = clue_type  # "question" veya "info"
        self.discovered = False
        self.anim_frame = random.uniform(0, math.pi * 2)
        self.size = 40
        self.highlight = False
        self.magnify_anim = 0
    
    def update(self):
        self.anim_frame += 0.08
        if self.magnify_anim > 0:
            self.magnify_anim -= 1
    
    def start_discover(self):
        self.magnify_anim = 60
    
    def draw(self, surface):
        if self.discovered:
            return
        
        # Parlayan soru isareti veya bilgi simgesi
        glow = abs(math.sin(self.anim_frame)) * 30
        
        # Zemin parlama
        glow_surf = pygame.Surface((self.size + 20, self.size + 20), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, (255, 255, 100, int(40 + glow)), 
                          (self.size//2 + 10, self.size//2 + 10), self.size//2 + 10)
        surface.blit(glow_surf, (self.x - 10, self.y - 10))
        
        # Buyutec animasyonu
        if self.magnify_anim > 0:
            mag_size = 60 + (60 - self.magnify_anim)
            mag_alpha = int(255 * (self.magnify_anim / 60))
            # Buyutec cercevesi
            pygame.draw.circle(surface, (200, 180, 100), 
                             (self.x + self.size//2, self.y + self.size//2), int(mag_size//2), 4)
            pygame.draw.line(surface, (150, 130, 80),
                           (self.x + self.size//2 + mag_size//3, self.y + self.size//2 + mag_size//3),
                           (self.x + self.size//2 + mag_size//2 + 10, self.y + self.size//2 + mag_size//2 + 10), 6)
        
        # Ana simge
        if self.clue_type == "question":
            # Soru isareti
            pygame.draw.circle(surface, (100, 50, 150), (self.x + self.size//2, self.y + self.size//2), self.size//2)
            pygame.draw.circle(surface, (150, 100, 200), (self.x + self.size//2, self.y + self.size//2), self.size//2 - 3)
            q_text = font_medium.render("?", True, WHITE)
            surface.blit(q_text, (self.x + self.size//2 - q_text.get_width()//2, 
                                 self.y + self.size//2 - q_text.get_height()//2))
        else:
            # Bilgi simgesi
            pygame.draw.circle(surface, (50, 100, 150), (self.x + self.size//2, self.y + self.size//2), self.size//2)
            pygame.draw.circle(surface, (100, 150, 200), (self.x + self.size//2, self.y + self.size//2), self.size//2 - 3)
            i_text = font_medium.render("i", True, WHITE)
            surface.blit(i_text, (self.x + self.size//2 - i_text.get_width()//2, 
                                 self.y + self.size//2 - i_text.get_height()//2))
        
        # Highlight - E tusu
        if self.highlight:
            e_bg = pygame.Rect(self.x + self.size//2 - 12, self.y - 30, 24, 24)
            pygame.draw.rect(surface, (0, 0, 0, 200), e_bg, border_radius=5)
            pygame.draw.rect(surface, YELLOW, e_bg, 2, border_radius=5)
            e_text = font_tiny.render("E", True, YELLOW)
            surface.blit(e_text, (e_bg.centerx - e_text.get_width()//2, e_bg.centery - e_text.get_height()//2))
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)


class DetectiveBot:
    """Dedektif Robot - CLUE-BOT - Ipuclarini bulan ve soruları soran robot"""
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 50
        self.height = 70
        self.anim_frame = 0
        self.magnify_anim = 0
        self.is_investigating = False
        self.found_clue = False
    
    def update(self):
        self.anim_frame += 0.1
        if self.magnify_anim > 0:
            self.magnify_anim -= 1
            if self.magnify_anim <= 0:
                self.is_investigating = False
    
    def start_investigate(self):
        self.is_investigating = True
        self.magnify_anim = 40
    
    def draw(self, surface, investigating_x=None, investigating_y=None):
        hover = math.sin(self.anim_frame * 0.8) * 2
        
        # Golge
        pygame.draw.ellipse(surface, (0, 0, 0, 40), 
                           (self.x + 5, self.y + self.height - 5, self.width - 10, 10))
        
        # Bacaklar - tekerlek
        wheel_y = self.y + self.height - 12 + hover
        pygame.draw.circle(surface, (60, 60, 70), (self.x + 15, int(wheel_y)), 10)
        pygame.draw.circle(surface, (80, 80, 90), (self.x + 15, int(wheel_y)), 6)
        pygame.draw.circle(surface, (60, 60, 70), (self.x + self.width - 15, int(wheel_y)), 10)
        pygame.draw.circle(surface, (80, 80, 90), (self.x + self.width - 15, int(wheel_y)), 6)
        
        # Govde - dedektif palto seklinde
        body_color = (80, 70, 50)  # Kahverengi palto
        pygame.draw.rect(surface, (50, 45, 35), (self.x + 8, self.y + 20 + hover, self.width - 16, 40), border_radius=8)
        pygame.draw.rect(surface, body_color, (self.x + 10, self.y + 22 + hover, self.width - 20, 36), border_radius=6)
        
        # Palto detaylari - dugmeler
        for i in range(3):
            pygame.draw.circle(surface, (200, 180, 100), (self.x + self.width//2, int(self.y + 28 + i * 10 + hover)), 3)
        
        # Kafa - robot kafa
        head_color = (100, 100, 110)
        pygame.draw.rect(surface, (70, 70, 80), (self.x + 12, self.y + 2 + hover, 26, 22), border_radius=6)
        pygame.draw.rect(surface, head_color, (self.x + 14, self.y + 4 + hover, 22, 18), border_radius=4)
        
        # Dedektif sapka
        hat_color = (60, 50, 40)
        pygame.draw.ellipse(surface, hat_color, (self.x + 8, self.y - 2 + hover, 34, 12))
        pygame.draw.rect(surface, hat_color, (self.x + 12, self.y - 10 + hover, 26, 12), border_radius=4)
        # Sapka seridi
        pygame.draw.rect(surface, (100, 80, 50), (self.x + 12, self.y - 3 + hover, 26, 3))
        
        # Gozler - bir tanesi buyutec
        # Normal goz
        pygame.draw.circle(surface, (0, 200, 255), (self.x + 18, int(self.y + 10 + hover)), 4)
        pygame.draw.circle(surface, (150, 230, 255), (self.x + 18, int(self.y + 9 + hover)), 2)
        
        # Buyutec goz (sag)
        mag_bob = math.sin(self.anim_frame * 2) * 2 if self.is_investigating else 0
        # Buyutec cercevesi
        pygame.draw.circle(surface, (180, 150, 80), (self.x + 32 + int(mag_bob), int(self.y + 10 + hover)), 8, 2)
        # Buyutec cami
        pygame.draw.circle(surface, (200, 220, 255, 150), (self.x + 32 + int(mag_bob), int(self.y + 10 + hover)), 6)
        # Buyutec sapi
        pygame.draw.line(surface, (150, 120, 60), 
                        (self.x + 38 + int(mag_bob), int(self.y + 16 + hover)),
                        (self.x + 45 + int(mag_bob), int(self.y + 23 + hover)), 3)
        
        # Anten
        ant_sway = math.sin(self.anim_frame * 1.2) * 2
        pygame.draw.line(surface, (100, 100, 110), 
                        (self.x + self.width//2, self.y - 10 + hover),
                        (int(self.x + self.width//2 + ant_sway), int(self.y - 22 + hover)), 2)
        # Anten lambasi - sari (arastirma modu)
        ant_color = (255, 200, 50) if self.is_investigating else (100, 150, 200)
        pygame.draw.circle(surface, ant_color, (int(self.x + self.width//2 + ant_sway), int(self.y - 22 + hover)), 4)
        
        # Kollar
        arm_angle = math.sin(self.anim_frame) * 5
        # Sol kol
        pygame.draw.rect(surface, (70, 60, 45), (self.x + 3, self.y + 25 + hover + arm_angle, 8, 18), border_radius=3)
        # Sag kol - buyutec tutuyor
        pygame.draw.rect(surface, (70, 60, 45), (self.x + self.width - 11, self.y + 25 + hover - arm_angle, 8, 18), border_radius=3)
        
        # Arastirma yapiyorsa buyutec isini goster
        if self.is_investigating and investigating_x and investigating_y:
            # Isik huzmesi
            pygame.draw.line(surface, (255, 255, 200, 100),
                           (self.x + 40, self.y + 15 + hover),
                           (investigating_x, investigating_y), 2)
            # Buyutec dairesi hedefte
            mag_size = 30 + abs(math.sin(self.anim_frame * 3)) * 10
            pygame.draw.circle(surface, (255, 255, 200), (investigating_x, investigating_y), int(mag_size), 2)
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)


# ==================== DIYALOG KUTUSU ====================
class DialogueBox:
    def __init__(self):
        self.active = False
        self.text = ""
        self.speaker = ""
        self.char_index = 0
        self.finished = False
        self.portrait_anim = 0
        self.is_detective = False
    
    def show(self, speaker, text, is_detective=False):
        self.active = True
        self.speaker = speaker
        self.text = text
        self.char_index = 0
        self.finished = False
        self.is_detective = is_detective  # Dedektif mi konusuyor
    
    def update(self):
        if self.active and not self.finished:
            self.char_index += 2
            if self.char_index >= len(self.text):
                self.char_index = len(self.text)
                self.finished = True
        self.portrait_anim += 0.1
    
    def skip(self):
        if not self.finished:
            self.char_index = len(self.text)
            self.finished = True
        else:
            self.active = False
    
    def draw(self, surface):
        if not self.active:
            return
        
        # Arka plan
        box_rect = pygame.Rect(40, SCREEN_HEIGHT - 210, SCREEN_WIDTH - 80, 170)
        
        # Golge
        shadow = box_rect.copy()
        shadow.x += 5
        shadow.y += 5
        pygame.draw.rect(surface, (0, 0, 0, 100), shadow, border_radius=15)
        
        # Ana kutu
        pygame.draw.rect(surface, (20, 50, 20), box_rect, border_radius=15)
        pygame.draw.rect(surface, (100, 180, 100), box_rect, 4, border_radius=15)
        
        # Portre alani
        portrait_rect = pygame.Rect(box_rect.x + 15, box_rect.y + 15, 100, 100)
        
        px = portrait_rect.centerx
        py = portrait_rect.centery
        hover = math.sin(self.portrait_anim) * 2
        
        if self.is_detective:
            # Dedektif robot portresi (CLUE-BOT)
            pygame.draw.rect(surface, (30, 25, 20), portrait_rect, border_radius=10)
            pygame.draw.rect(surface, (200, 180, 100), portrait_rect, 2, border_radius=10)
            
            # Dedektif govde - kahverengi palto
            pygame.draw.rect(surface, (60, 50, 40), (px - 22, py + 8 + hover, 44, 32), border_radius=6)
            pygame.draw.rect(surface, (80, 70, 50), (px - 19, py + 11 + hover, 38, 26), border_radius=4)
            # Dugmeler
            for i in range(2):
                pygame.draw.circle(surface, (200, 180, 100), (px, int(py + 18 + i * 10 + hover)), 3)
            
            # Dedektif kafa
            pygame.draw.rect(surface, (70, 70, 80), (px - 18, py - 22 + hover, 36, 28), border_radius=6)
            pygame.draw.rect(surface, (90, 90, 100), (px - 15, py - 19 + hover, 30, 22), border_radius=4)
            
            # Dedektif sapka
            pygame.draw.ellipse(surface, (60, 50, 40), (px - 22, py - 28 + hover, 44, 14))
            pygame.draw.rect(surface, (60, 50, 40), (px - 15, py - 38 + hover, 30, 14), border_radius=5)
            pygame.draw.rect(surface, (100, 80, 50), (px - 15, py - 26 + hover, 30, 4))
            
            # Gozler - biri buyutec
            pygame.draw.circle(surface, (0, 200, 255), (px - 6, int(py - 10 + hover)), 4)
            pygame.draw.circle(surface, (150, 230, 255), (px - 6, int(py - 11 + hover)), 2)
            # Buyutec goz
            pygame.draw.circle(surface, (180, 150, 80), (px + 8, int(py - 10 + hover)), 7, 2)
            pygame.draw.circle(surface, (200, 220, 255), (px + 8, int(py - 10 + hover)), 5)
            pygame.draw.line(surface, (150, 120, 60), (px + 13, int(py - 5 + hover)), (px + 20, int(py + 2 + hover)), 3)
            
            # Anten - sari isik
            ant_sway = math.sin(self.portrait_anim * 1.2) * 2
            pygame.draw.line(surface, (100, 100, 110), (px, py - 38 + hover), (int(px + ant_sway), int(py - 48 + hover)), 2)
            pygame.draw.circle(surface, (255, 200, 50), (int(px + ant_sway), int(py - 48 + hover)), 4)
        else:
            # Normal ECO-BOT portresi
            pygame.draw.rect(surface, (20, 30, 20), portrait_rect, border_radius=10)
            pygame.draw.rect(surface, (0, 200, 100), portrait_rect, 2, border_radius=10)
            
            # Robot govde
            pygame.draw.rect(surface, (70, 70, 80), (px - 25, py + 5 + hover, 50, 35), border_radius=8)
            pygame.draw.rect(surface, (80, 140, 80), (px - 22, py + 8 + hover, 44, 29), border_radius=6)
            
            # LED'ler govdede
            for i in range(3):
                led_color = (0, 255, 100) if (self.portrait_anim * 2 + i) % 3 < 1.5 else (0, 80, 40)
                pygame.draw.circle(surface, led_color, (px - 12 + i * 12, int(py + 32 + hover)), 3)
            
            # Robot kafa
            pygame.draw.rect(surface, (60, 60, 70), (px - 20, py - 25 + hover, 40, 32), border_radius=8)
            pygame.draw.rect(surface, (80, 80, 90), (px - 17, py - 22 + hover, 34, 26), border_radius=6)
            
            # Ekran (yuz)
            pygame.draw.rect(surface, (20, 40, 20), (px - 14, py - 18 + hover, 28, 18), border_radius=4)
            
            # Robot gozler
            eye_glow = int(180 + math.sin(self.portrait_anim * 3) * 75)
            pygame.draw.circle(surface, (0, eye_glow, 80), (px - 6, int(py - 12 + hover)), 5)
            pygame.draw.circle(surface, (0, eye_glow, 80), (px + 6, int(py - 12 + hover)), 5)
            pygame.draw.circle(surface, (150, 255, 150), (px - 6, int(py - 13 + hover)), 2)
            pygame.draw.circle(surface, (150, 255, 150), (px + 6, int(py - 13 + hover)), 2)
            
            # Robot agiz (LED cizgi)
            mouth_w = 10 + int(math.sin(self.portrait_anim * 2) * 4)
            pygame.draw.line(surface, (0, 200, 100), (px - mouth_w//2, int(py - 3 + hover)), (px + mouth_w//2, int(py - 3 + hover)), 2)
            
            # Anten
            ant_sway = math.sin(self.portrait_anim * 1.5) * 3
            pygame.draw.line(surface, (100, 100, 110), (px, py - 25 + hover), (int(px + ant_sway), int(py - 40 + hover)), 2)
            ant_color = (255, 50, 50) if math.sin(self.portrait_anim * 4) > 0 else (150, 30, 30)
            pygame.draw.circle(surface, ant_color, (int(px + ant_sway), int(py - 40 + hover)), 4)
            
            # Kollar
            pygame.draw.rect(surface, (60, 60, 70), (px - 30, py + 10 + hover, 8, 18), border_radius=3)
            pygame.draw.rect(surface, (60, 60, 70), (px + 22, py + 10 + hover, 8, 18), border_radius=3)
        
        # Konusmaci adi
        speaker_bg = pygame.Rect(box_rect.x + 130, box_rect.y + 10, 200, 32)
        pygame.draw.rect(surface, DARK_GREEN, speaker_bg, border_radius=8)
        speaker_text = font_small.render(self.speaker, True, WHITE)
        surface.blit(speaker_text, (speaker_bg.x + 10, speaker_bg.centery - speaker_text.get_height()//2))
        
        # Metin
        display_text = self.text[:self.char_index]
        text_area = pygame.Rect(box_rect.x + 130, box_rect.y + 50, box_rect.width - 160, 100)
        
        words = display_text.split(' ')
        lines = []
        current_line = ""
        for word in words:
            test_line = current_line + word + " "
            if font_small.size(test_line)[0] < text_area.width:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = word + " "
        lines.append(current_line)
        
        for i, line in enumerate(lines[:3]):
            text_surface = font_small.render(line, True, WHITE)
            surface.blit(text_surface, (text_area.x, text_area.y + i * 32))
        
        # Devam gostergesi
        if self.finished:
            indicator_y = box_rect.bottom - 30 + math.sin(self.portrait_anim * 3) * 3
            pygame.draw.polygon(surface, YELLOW, [
                (box_rect.right - 50, indicator_y),
                (box_rect.right - 35, indicator_y),
                (box_rect.right - 42, indicator_y + 10)
            ])
            hint = font_tiny.render("SPACE / ENTER", True, YELLOW)
            surface.blit(hint, (box_rect.right - 130, box_rect.bottom - 30))


# ==================== QUIZ KUTUSU ====================
class QuizBox:
    def __init__(self):
        self.active = False
        self.question = ""
        self.options = []
        self.correct_index = 0
        self.explanation = ""
        self.selected = -1
        self.answered = False
        self.result_timer = 0
        self.hover_option = -1
    
    def show(self, question, options, correct_index, explanation=""):
        self.active = True
        self.question = question
        self.options = options
        self.correct_index = correct_index
        self.explanation = explanation
        self.selected = -1
        self.answered = False
        self.result_timer = 0
        self.hover_option = -1
    
    def select(self, index):
        if not self.answered and 0 <= index < len(self.options):
            self.selected = index
            self.answered = True
            self.result_timer = 150
            return self.selected == self.correct_index
        return None
    
    def update(self, mouse_pos):
        if self.answered:
            self.result_timer -= 1
            if self.result_timer <= 0:
                self.active = False
        else:
            # Hover kontrolu
            box_rect = pygame.Rect(SCREEN_WIDTH // 2 - 400, SCREEN_HEIGHT // 2 - 250, 800, 500)
            self.hover_option = -1
            for i in range(len(self.options)):
                opt_rect = pygame.Rect(box_rect.x + 50, box_rect.y + 180 + i * 75, 700, 60)
                if opt_rect.collidepoint(mouse_pos):
                    self.hover_option = i
    
    def draw(self, surface):
        if not self.active:
            return
        
        # Karartma
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        surface.blit(overlay, (0, 0))
        
        # Ana kutu
        box_rect = pygame.Rect(SCREEN_WIDTH // 2 - 400, SCREEN_HEIGHT // 2 - 250, 800, 500)
        
        # Golge
        shadow = box_rect.copy()
        shadow.x += 8
        shadow.y += 8
        pygame.draw.rect(surface, (0, 0, 0, 150), shadow, border_radius=20)
        
        # Kutu
        pygame.draw.rect(surface, CREAM, box_rect, border_radius=20)
        pygame.draw.rect(surface, DARK_GREEN, box_rect, 5, border_radius=20)
        
        # Baslik
        title_bg = pygame.Rect(box_rect.centerx - 150, box_rect.y - 25, 300, 50)
        pygame.draw.rect(surface, DARK_GREEN, title_bg, border_radius=25)
        title = font_medium.render("SORU ZAMANI!", True, YELLOW)
        surface.blit(title, (title_bg.centerx - title.get_width()//2, title_bg.centery - title.get_height()//2))
        
        # Soru
        q_words = self.question.split(' ')
        q_lines = []
        q_current = ""
        for word in q_words:
            if font_medium.size(q_current + word)[0] < box_rect.width - 80:
                q_current += word + " "
            else:
                q_lines.append(q_current)
                q_current = word + " "
        q_lines.append(q_current)
        
        for i, line in enumerate(q_lines[:2]):
            q_text = font_medium.render(line, True, BLACK)
            surface.blit(q_text, (box_rect.x + 40, box_rect.y + 50 + i * 45))
        
        # Secenekler
        for i, option in enumerate(self.options):
            opt_rect = pygame.Rect(box_rect.x + 50, box_rect.y + 180 + i * 75, 700, 60)
            
            if self.answered:
                if i == self.correct_index:
                    color = (0, 180, 0)
                    border_color = (0, 220, 0)
                elif i == self.selected:
                    color = (200, 50, 50)
                    border_color = (255, 80, 80)
                else:
                    color = (150, 150, 150)
                    border_color = (180, 180, 180)
            else:
                if i == self.hover_option:
                    color = (0, 120, 200)
                    border_color = (0, 150, 255)
                else:
                    color = (0, 80, 150)
                    border_color = (0, 100, 180)
            
            # Golge
            opt_shadow = opt_rect.copy()
            opt_shadow.y += 3
            pygame.draw.rect(surface, (0, 0, 0, 80), opt_shadow, border_radius=12)
            
            pygame.draw.rect(surface, color, opt_rect, border_radius=12)
            pygame.draw.rect(surface, border_color, opt_rect, 3, border_radius=12)
            
            # Numara
            num_circle = pygame.Rect(opt_rect.x + 10, opt_rect.centery - 18, 36, 36)
            pygame.draw.circle(surface, WHITE, num_circle.center, 18)
            num_text = font_medium.render(str(i + 1), True, color)
            surface.blit(num_text, (num_circle.centerx - num_text.get_width()//2, num_circle.centery - num_text.get_height()//2))
            
            # Secenek metni
            opt_text = font_small.render(option[:50], True, WHITE)
            surface.blit(opt_text, (opt_rect.x + 60, opt_rect.centery - opt_text.get_height()//2))
            
            # Dogru/Yanlis isareti
            if self.answered:
                if i == self.correct_index:
                    pygame.draw.circle(surface, WHITE, (opt_rect.right - 35, opt_rect.centery), 15)
                    # Tik isareti
                    pygame.draw.lines(surface, (0, 180, 0), False, [
                        (opt_rect.right - 45, opt_rect.centery),
                        (opt_rect.right - 35, opt_rect.centery + 8),
                        (opt_rect.right - 22, opt_rect.centery - 8)
                    ], 4)
                elif i == self.selected and i != self.correct_index:
                    pygame.draw.circle(surface, WHITE, (opt_rect.right - 35, opt_rect.centery), 15)
                    # X isareti
                    pygame.draw.line(surface, (200, 50, 50), (opt_rect.right - 45, opt_rect.centery - 8), (opt_rect.right - 25, opt_rect.centery + 8), 4)
                    pygame.draw.line(surface, (200, 50, 50), (opt_rect.right - 25, opt_rect.centery - 8), (opt_rect.right - 45, opt_rect.centery + 8), 4)
        
        # Sonuc
        if self.answered:
            result_y = box_rect.bottom - 80
            if self.selected == self.correct_index:
                result_bg = pygame.Rect(box_rect.centerx - 150, result_y, 300, 45)
                pygame.draw.rect(surface, (0, 180, 0), result_bg, border_radius=22)
                result_text = font_medium.render("DOGRU! +10", True, WHITE)
            else:
                result_bg = pygame.Rect(box_rect.centerx - 150, result_y, 300, 45)
                pygame.draw.rect(surface, (200, 50, 50), result_bg, border_radius=22)
                result_text = font_medium.render("YANLIS! -10", True, WHITE)
            surface.blit(result_text, (result_bg.centerx - result_text.get_width()//2, result_bg.centery - result_text.get_height()//2))
            
            # Aciklama
            if self.explanation:
                exp_text = font_tiny.render(self.explanation[:90], True, DARK_GRAY)
                surface.blit(exp_text, (box_rect.centerx - exp_text.get_width()//2, box_rect.bottom - 30))


# ==================== HUD ====================
class HUD:
    def __init__(self):
        self.score = 0
        self.animals_rescued = 0
        self.items_collected = 0
        self.fires_extinguished = 0
        self.correct_answers = 0
        self.wrong_answers = 0
        self.combo = 0
        self.max_combo = 0
        self.combo_timer = 0
        self.knowledge_cards = []
        self.show_cards = False
        self.notifications = []
        self.time_left = 0
        self.show_time = False
    
    def add_score(self, points, combo_eligible=True):
        if combo_eligible and points > 0:
            self.combo += 1
            self.combo_timer = 180
            if self.combo > self.max_combo:
                self.max_combo = self.combo
            if self.combo > 1:
                bonus = min(self.combo * 2, 20)
                points += bonus
        
        self.score += points
        if points > 0:
            self.add_notification(f"+{points}", GREEN if points > 15 else YELLOW)
        elif points < 0:
            self.add_notification(str(points), RED)
            self.combo = 0
    
    def add_notification(self, text, color=YELLOW):
        self.notifications.append({"text": text, "color": color, "timer": 60, "y": 0})
    
    def add_knowledge_card(self, card):
        if card not in self.knowledge_cards:
            self.knowledge_cards.append(card)
            self.add_notification("Yeni Bilgi Karti!", LIGHT_BLUE)
    
    def update(self):
        # Combo timer
        if self.combo_timer > 0:
            self.combo_timer -= 1
            if self.combo_timer <= 0:
                self.combo = 0
        
        # Notifications
        for notif in self.notifications[:]:
            notif["timer"] -= 1
            notif["y"] -= 1
            if notif["timer"] <= 0:
                self.notifications.remove(notif)
        
        # Time
        if self.show_time and self.time_left > 0:
            self.time_left -= 1
    
    def draw(self, surface, level_name=""):
        # Ust panel
        panel = pygame.Surface((SCREEN_WIDTH, 65), pygame.SRCALPHA)
        panel.fill((20, 40, 20, 230))
        surface.blit(panel, (0, 0))
        pygame.draw.line(surface, (100, 180, 100), (0, 65), (SCREEN_WIDTH, 65), 3)
        
        # Seviye adi
        level_text = font_small.render(level_name, True, WHITE)
        surface.blit(level_text, (20, 18))
        
        # Puan
        score_bg = pygame.Rect(SCREEN_WIDTH - 180, 10, 160, 45)
        pygame.draw.rect(surface, (0, 80, 0), score_bg, border_radius=22)
        pygame.draw.rect(surface, YELLOW, score_bg, 2, border_radius=22)
        score_text = font_medium.render(str(self.score), True, YELLOW)
        surface.blit(score_text, (score_bg.centerx - score_text.get_width()//2, score_bg.centery - score_text.get_height()//2))
        
        # Combo
        if self.combo > 1:
            combo_text = font_medium.render(f"x{self.combo} COMBO!", True, ORANGE)
            combo_x = SCREEN_WIDTH - 180 - combo_text.get_width() - 20
            surface.blit(combo_text, (combo_x, 18))
            # Combo bar
            bar_width = 100
            bar_fill = (self.combo_timer / 180) * bar_width
            pygame.draw.rect(surface, DARK_GRAY, (combo_x, 50, bar_width, 6), border_radius=3)
            pygame.draw.rect(surface, ORANGE, (combo_x, 50, bar_fill, 6), border_radius=3)
        
        # Istatistikler - daha saga kaydirildi (orman ismiyle cakismamasi icin)
        stats_x = 480
        
        # Hayvan
        pygame.draw.circle(surface, (255, 220, 220), (stats_x, 32), 18)
        pygame.draw.circle(surface, (255, 180, 180), (stats_x - 5, 25), 4)
        pygame.draw.circle(surface, (255, 180, 180), (stats_x + 5, 25), 4)
        pygame.draw.circle(surface, BLACK, (stats_x - 3, 30), 2)
        pygame.draw.circle(surface, BLACK, (stats_x + 3, 30), 2)
        animal_text = font_small.render(f"x{self.animals_rescued}", True, WHITE)
        surface.blit(animal_text, (stats_x + 25, 22))
        
        # Atik
        stats_x += 80
        pygame.draw.rect(surface, (200, 230, 255), (stats_x - 8, 22, 16, 22), border_radius=3)
        pygame.draw.line(surface, WHITE, (stats_x - 4, 28), (stats_x - 4, 38), 2)
        item_text = font_small.render(f"x{self.items_collected}", True, WHITE)
        surface.blit(item_text, (stats_x + 15, 22))
        
        # Yangin
        stats_x += 70
        pygame.draw.polygon(surface, ORANGE, [(stats_x, 45), (stats_x - 12, 22), (stats_x + 12, 22)])
        pygame.draw.polygon(surface, YELLOW, [(stats_x, 40), (stats_x - 6, 28), (stats_x + 6, 28)])
        fire_text = font_small.render(f"x{self.fires_extinguished}", True, WHITE)
        surface.blit(fire_text, (stats_x + 18, 22))
        
        # Dogru/Yanlis
        stats_x += 80
        pygame.draw.circle(surface, GREEN, (stats_x, 28), 10)
        pygame.draw.lines(surface, WHITE, False, [(stats_x - 5, 28), (stats_x - 1, 33), (stats_x + 6, 22)], 2)
        correct_text = font_tiny.render(str(self.correct_answers), True, WHITE)
        surface.blit(correct_text, (stats_x + 15, 22))
        
        pygame.draw.circle(surface, RED, (stats_x + 50, 28), 10)
        pygame.draw.line(surface, WHITE, (stats_x + 44, 22), (stats_x + 56, 34), 2)
        pygame.draw.line(surface, WHITE, (stats_x + 56, 22), (stats_x + 44, 34), 2)
        wrong_text = font_tiny.render(str(self.wrong_answers), True, WHITE)
        surface.blit(wrong_text, (stats_x + 65, 22))
        
        # Bilgi kartlari butonu
        cards_btn = pygame.Rect(stats_x + 90, 12, 120, 40)
        btn_color = GREEN if self.show_cards else DARK_GREEN
        pygame.draw.rect(surface, btn_color, cards_btn, border_radius=20)
        pygame.draw.rect(surface, WHITE, cards_btn, 2, border_radius=20)
        cards_text = font_tiny.render(f"KARTLAR ({len(self.knowledge_cards)})", True, WHITE)
        surface.blit(cards_text, (cards_btn.centerx - cards_text.get_width()//2, cards_btn.centery - cards_text.get_height()//2))
        
        # Bildirimler
        for i, notif in enumerate(self.notifications[-5:]):
            alpha = min(255, notif["timer"] * 8)
            notif_text = font_medium.render(notif["text"], True, notif["color"])
            ny = 100 + notif["y"] + i * 40
            surface.blit(notif_text, (SCREEN_WIDTH // 2 - notif_text.get_width()//2, ny))
        
        # Bilgi kartlari paneli
        if self.show_cards:
            self.draw_knowledge_cards(surface)
    
    def draw_knowledge_cards(self, surface):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 220))
        surface.blit(overlay, (0, 0))
        
        panel = pygame.Rect(100, 80, SCREEN_WIDTH - 200, SCREEN_HEIGHT - 160)
        pygame.draw.rect(surface, CREAM, panel, border_radius=20)
        pygame.draw.rect(surface, DARK_GREEN, panel, 5, border_radius=20)
        
        title = font_large.render("BILGI KARTLARI", True, DARK_GREEN)
        surface.blit(title, (panel.centerx - title.get_width()//2, panel.y + 15))
        
        if not self.knowledge_cards:
            empty = font_medium.render("Henuz bilgi karti toplamadiniz!", True, GRAY)
            surface.blit(empty, (panel.centerx - empty.get_width()//2, panel.centery - 20))
        else:
            for i, card in enumerate(self.knowledge_cards[:6]):
                row = i // 2
                col = i % 2
                card_rect = pygame.Rect(panel.x + 30 + col * (panel.width//2 - 20), panel.y + 80 + row * 150, panel.width//2 - 50, 130)
                
                pygame.draw.rect(surface, WHITE, card_rect, border_radius=12)
                pygame.draw.rect(surface, GREEN, card_rect, 3, border_radius=12)
                
                # Kart numarasi
                num_circle = pygame.Rect(card_rect.x + 10, card_rect.y + 10, 30, 30)
                pygame.draw.circle(surface, DARK_GREEN, num_circle.center, 15)
                num_text = font_small.render(str(i + 1), True, WHITE)
                surface.blit(num_text, (num_circle.centerx - num_text.get_width()//2, num_circle.centery - num_text.get_height()//2))
                
                # Baslik
                card_title = font_small.render(card.get("title", "Bilgi"), True, DARK_GREEN)
                surface.blit(card_title, (card_rect.x + 50, card_rect.y + 12))
                
                # Metin
                text = card.get("text", "")
                words = text.split()
                lines = []
                current = ""
                for word in words:
                    if font_tiny.size(current + word)[0] < card_rect.width - 30:
                        current += word + " "
                    else:
                        lines.append(current)
                        current = word + " "
                lines.append(current)
                
                for j, line in enumerate(lines[:4]):
                    line_text = font_tiny.render(line, True, BLACK)
                    surface.blit(line_text, (card_rect.x + 15, card_rect.y + 50 + j * 20))
        
        close_hint = font_small.render("Kapatmak icin TAB veya ESC", True, GRAY)
        surface.blit(close_hint, (panel.centerx - close_hint.get_width()//2, panel.bottom - 40))


# ==================== YARDIMCI FONKSIYONLAR ====================
def draw_gradient_rect(surface, color1, color2, rect):
    for i in range(rect.height):
        ratio = i / rect.height
        r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
        g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
        b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
        pygame.draw.line(surface, (r, g, b), (rect.x, rect.y + i), (rect.x + rect.width, rect.y + i))


def draw_tree(surface, x, y, size=1.0, tree_type="pine"):
    trunk_w = int(18 * size)
    trunk_h = int(35 * size)
    
    if tree_type == "burned":
        # Yanmis agac
        pygame.draw.rect(surface, (40, 30, 20), (x - trunk_w//2, y - trunk_h, trunk_w, trunk_h), border_radius=2)
        # Yanmis dallar
        pygame.draw.line(surface, (30, 25, 15), (x, y - trunk_h), (x - 15 * size, y - trunk_h - 20 * size), 3)
        pygame.draw.line(surface, (30, 25, 15), (x, y - trunk_h), (x + 12 * size, y - trunk_h - 15 * size), 3)
        return
    
    # Govde
    pygame.draw.rect(surface, BROWN, (x - trunk_w//2, y - trunk_h, trunk_w, trunk_h), border_radius=3)
    pygame.draw.rect(surface, DARK_BROWN, (x - trunk_w//2 + 3, y - trunk_h, trunk_w//3, trunk_h))
    
    if tree_type == "pine" or tree_type == "kizilcam":
        # Kızılçam - Akdeniz tipi, kırmızımsı gövde, geniş üçgen
        if tree_type == "kizilcam":
            pygame.draw.rect(surface, (139, 69, 50), (x - trunk_w//2, y - trunk_h, trunk_w, trunk_h), border_radius=3)
        for i, (off, leaf_size) in enumerate([(0, 55), (-15, 45), (-28, 35)]):
            ls = int(leaf_size * size)
            ly = y - trunk_h + off * size
            color = (0, 100 + i * 20, 0)
            pygame.draw.polygon(surface, color, [(x, ly - ls), (x - ls//2, ly), (x + ls//2, ly)])
    
    elif tree_type == "karacam":
        # Karaçam - koyu yeşil, daha sık iğne yaprak, konik
        for i, (off, leaf_size) in enumerate([(0, 50), (-12, 42), (-22, 34), (-30, 26)]):
            ls = int(leaf_size * size)
            ly = y - trunk_h + off * size
            color = (0, 60 + i * 15, 20)  # Daha koyu yeşil
            pygame.draw.polygon(surface, color, [(x, ly - ls), (x - ls//2, ly), (x + ls//2, ly)])
    
    elif tree_type == "ladin":
        # Ladin - uzun, dar, sivri, Karadeniz tipi
        for i, (off, leaf_size) in enumerate([(0, 35), (-10, 30), (-18, 25), (-25, 20), (-31, 15)]):
            ls = int(leaf_size * size)
            ly = y - trunk_h + off * size
            color = (10, 80 + i * 12, 30)
            pygame.draw.polygon(surface, color, [(x, ly - ls), (x - ls//2, ly), (x + ls//2, ly)])
    
    elif tree_type == "koknar" or tree_type == "goknar":
        # Köknar/Göknar - piramit şekilli, düzgün katmanlar
        for i in range(5):
            layer_w = int((50 - i * 8) * size)
            ly = y - trunk_h - i * int(12 * size)
            color = (15, 90 + i * 10, 35)
            pygame.draw.polygon(surface, color, [(x, ly - int(15 * size)), (x - layer_w//2, ly), (x + layer_w//2, ly)])
    
    elif tree_type == "kayin":
        # Kayın - geniş, yuvarlak taç, açık yeşil (büyütüldü)
        crown_size = int(65 * size)
        pygame.draw.circle(surface, (60, 140, 60), (x, int(y - trunk_h - crown_size//2)), crown_size)
        pygame.draw.circle(surface, (80, 160, 70), (x - crown_size//3, int(y - trunk_h - crown_size//2)), int(crown_size * 0.7))
        pygame.draw.circle(surface, (90, 170, 80), (x + crown_size//3, int(y - trunk_h - crown_size//3)), int(crown_size * 0.6))
    
    elif tree_type == "kestane":
        # Kestane - geniş taç, koyu yeşil, dikenli meyve (büyütüldü)
        crown_size = int(62 * size)
        pygame.draw.circle(surface, (40, 100, 40), (x, int(y - trunk_h - crown_size//2)), crown_size)
        pygame.draw.circle(surface, (50, 115, 45), (x - crown_size//4, int(y - trunk_h - crown_size//2 - 5)), int(crown_size * 0.6))
        pygame.draw.circle(surface, (45, 110, 42), (x + crown_size//4, int(y - trunk_h - crown_size//3)), int(crown_size * 0.5))
        # Kestane dikenleri
        pygame.draw.circle(surface, (139, 90, 43), (x + int(18 * size), int(y - trunk_h - crown_size//2)), int(7 * size))
    
    elif tree_type == "oak" or tree_type == "mese":
        # Meşe agaci - yuvarlak tac, güçlü gövde (büyütüldü)
        crown_size = int(60 * size)
        pygame.draw.circle(surface, (30, 90, 30), (x, int(y - trunk_h - crown_size//2)), crown_size)
        pygame.draw.circle(surface, (40, 110, 40), (x - crown_size//3, int(y - trunk_h - crown_size//2)), int(crown_size * 0.7))
        pygame.draw.circle(surface, (50, 120, 50), (x + crown_size//3, int(y - trunk_h - crown_size//3)), int(crown_size * 0.6))
    
    elif tree_type == "cedar" or tree_type == "sedir":
        # Sedir agaci - genis ve yayvan, Toros tipi
        for i in range(4):
            layer_w = int((65 - i * 12) * size)
            layer_h = int(15 * size)
            ly = y - trunk_h - i * layer_h
            color = (20 + i * 10, 80 + i * 15, 30)
            pygame.draw.ellipse(surface, color, (x - layer_w//2, ly - layer_h, layer_w, layer_h * 2))
    
    elif tree_type == "ardic":
        # Ardıç - küçük, yoğun, konik
        for i, (off, leaf_size) in enumerate([(0, 30), (-8, 25), (-15, 20)]):
            ls = int(leaf_size * size)
            ly = y - trunk_h + off * size
            color = (30, 70 + i * 15, 50)  # Mavimsi yeşil
            pygame.draw.polygon(surface, color, [(x, ly - ls), (x - ls//2, ly), (x + ls//2, ly)])
    
    elif tree_type == "defne":
        # Defne - küçük, yoğun yapraklı, aromatik
        crown_size = int(35 * size)
        pygame.draw.ellipse(surface, (30, 80, 30), (x - crown_size//2, int(y - trunk_h - crown_size), crown_size, int(crown_size * 1.3)))
        pygame.draw.ellipse(surface, (40, 95, 35), (x - crown_size//3, int(y - trunk_h - crown_size + 5), int(crown_size * 0.7), int(crown_size * 0.9)))
    
    elif tree_type == "sigla":
        # Sığla (Günlük) - geniş yapraklı, Hatay bölgesi (büyütüldü)
        crown_size = int(55 * size)
        pygame.draw.circle(surface, (50, 110, 50), (x, int(y - trunk_h - crown_size//2)), crown_size)
        pygame.draw.circle(surface, (60, 125, 55), (x - crown_size//4, int(y - trunk_h - crown_size//2 - 8)), int(crown_size * 0.6))
        pygame.draw.circle(surface, (55, 120, 52), (x + crown_size//3, int(y - trunk_h - crown_size//3)), int(crown_size * 0.5))
    
    elif tree_type == "maki":
        # Maki - alçak, çalı formunda, Akdeniz
        for i in range(3):
            bush_w = int((40 - i * 8) * size)
            bush_h = int((25 - i * 5) * size)
            bx = x + int((i - 1) * 12 * size)
            by = y - int(15 * size) - i * int(8 * size)
            color = (40 + i * 15, 90 + i * 10, 30)
            pygame.draw.ellipse(surface, color, (bx - bush_w//2, by - bush_h, bush_w, bush_h))
    
    elif tree_type == "saricam":
        # Sarıçam - uzun, düz gövde, sarımsı kabuk, Doğu Anadolu
        pygame.draw.rect(surface, (180, 140, 80), (x - trunk_w//2, y - trunk_h, trunk_w, trunk_h), border_radius=3)
        for i, (off, leaf_size) in enumerate([(0, 45), (-12, 38), (-22, 30), (-30, 22)]):
            ls = int(leaf_size * size)
            ly = y - trunk_h + off * size
            color = (30, 100 + i * 12, 40)
            pygame.draw.polygon(surface, color, [(x, ly - ls), (x - ls//2, ly), (x + ls//2, ly)])
    
    elif tree_type == "ihlamur":
        # Ihlamur - kalp şekilli yapraklar, geniş taç (büyütüldü)
        crown_size = int(58 * size)
        pygame.draw.circle(surface, (70, 140, 50), (x, int(y - trunk_h - crown_size//2)), crown_size)
        pygame.draw.circle(surface, (85, 155, 60), (x - crown_size//4, int(y - trunk_h - crown_size//2)), int(crown_size * 0.65))
        pygame.draw.circle(surface, (80, 150, 55), (x + crown_size//4, int(y - trunk_h - crown_size//3)), int(crown_size * 0.55))
        # Ihlamur çiçekleri (sarı noktalar)
        pygame.draw.circle(surface, (220, 200, 80), (x - int(12 * size), int(y - trunk_h - crown_size//2)), int(5 * size))
        pygame.draw.circle(surface, (220, 200, 80), (x + int(14 * size), int(y - trunk_h - crown_size//3)), int(4 * size))
    
    elif tree_type == "gurgen":
        # Gürgen - ince yapraklı, düzgün taç (büyütüldü)
        crown_size = int(52 * size)
        pygame.draw.ellipse(surface, (50, 120, 45), (x - crown_size//2, int(y - trunk_h - crown_size * 1.2), crown_size, int(crown_size * 1.4)))
        pygame.draw.ellipse(surface, (60, 135, 50), (x - crown_size//3, int(y - trunk_h - crown_size), int(crown_size * 0.7), int(crown_size * 1.1)))
    
    else:  # mixed - karisik orman
        # Rastgele ağaç tipi seç
        rand_val = hash(str(x) + str(y)) % 100
        if rand_val < 33:
            # Üçgen (çam tipi)
            for i, (off, leaf_size) in enumerate([(0, 50), (-12, 40), (-22, 30)]):
                ls = int(leaf_size * size)
                ly = y - trunk_h + off * size
                color = (20, 100 + i * 15, 30)
                pygame.draw.polygon(surface, color, [(x, ly - ls), (x - ls//2, ly), (x + ls//2, ly)])
        elif rand_val < 66:
            # Yuvarlak (yaprak döken)
            crown_size = int(40 * size)
            pygame.draw.circle(surface, (35, 100, 35), (x, int(y - trunk_h - crown_size//2)), crown_size)
        else:
            # Elips (kayın tipi)
            crown_size = int(38 * size)
            pygame.draw.ellipse(surface, (45, 115, 45), (x - crown_size//2, int(y - trunk_h - crown_size), crown_size, int(crown_size * 1.2)))


def draw_cloud(surface, x, y, size=1.0):
    bs = int(35 * size)
    pygame.draw.circle(surface, WHITE, (x, y), bs)
    pygame.draw.circle(surface, WHITE, (x - bs, y + 8), int(bs * 0.7))
    pygame.draw.circle(surface, WHITE, (x + bs, y + 8), int(bs * 0.8))
    pygame.draw.circle(surface, WHITE, (x - bs//2, y - bs//3), int(bs * 0.5))
    pygame.draw.circle(surface, WHITE, (x + bs//2, y - bs//3), int(bs * 0.6))


def draw_mountain(surface, x, y, width, height, color):
    pygame.draw.polygon(surface, color, [(x, y), (x + width//2, y - height), (x + width, y)])
    pygame.draw.polygon(surface, WHITE, [
        (x + width//2 - width//10, y - height + height//5),
        (x + width//2, y - height),
        (x + width//2 + width//10, y - height + height//5)
    ])


def draw_turkey_map_ground(surface, rect, level_num, anim_frame):
    """Türkiye haritası kabartmalı zemin çiz"""
    from config import TURKEY_MAP_REGIONS, IMPORTANT_FORESTS
    
    # Zemin arka planı - toprak rengi
    pygame.draw.rect(surface, (120, 100, 70), rect)
    
    # Türkiye haritası bölgeleri
    map_x = rect.x
    map_y = rect.y
    map_w = rect.width
    map_h = rect.height
    
    # Her bölgeyi çiz
    for region_id, region_data in TURKEY_MAP_REGIONS.items():
        points = region_data["polygon_points"]
        color = region_data["color"]
        
        # Poligon noktalarını ekran koordinatlarına çevir
        screen_points = []
        for px, py in points:
            sx = map_x + int(px * map_w)
            sy = map_y + int(py * map_h)
            screen_points.append((sx, sy))
        
        # Bölgeyi çiz
        if len(screen_points) >= 3:
            pygame.draw.polygon(surface, color, screen_points)
            # Kenar çizgisi
            pygame.draw.polygon(surface, (color[0]//2, color[1]//2, color[2]//2), screen_points, 2)
    
    # Denizler (mavi alanlar)
    # Karadeniz
    pygame.draw.rect(surface, (40, 100, 160), (map_x, map_y, map_w, int(map_h * 0.08)))
    # Akdeniz
    pygame.draw.rect(surface, (50, 120, 180), (map_x, map_y + int(map_h * 0.75), map_w, int(map_h * 0.25)))
    # Ege
    pygame.draw.rect(surface, (45, 110, 170), (map_x, map_y + int(map_h * 0.25), int(map_w * 0.08), int(map_h * 0.5)))
    # Marmara Denizi
    pygame.draw.ellipse(surface, (55, 130, 190), (map_x + int(map_w * 0.18), map_y + int(map_h * 0.18), int(map_w * 0.12), int(map_h * 0.08)))
    
    # Önemli orman alanlarını işaretle
    for forest_id, forest_data in IMPORTANT_FORESTS.items():
        fx = map_x + int(forest_data["pos"][0] * map_w)
        fy = map_y + int(forest_data["pos"][1] * map_h)
        
        # Aktif seviye mi?
        is_active = forest_data.get("level", 0) == level_num
        
        if is_active:
            # Aktif orman - parlayan daire
            pulse = abs(math.sin(anim_frame * 0.1)) * 8
            pygame.draw.circle(surface, (255, 200, 50), (fx, fy), int(12 + pulse))
            pygame.draw.circle(surface, (255, 100, 50), (fx, fy), 8)
            # İsim etiketi
            name_text = font_tiny.render(forest_data["name"], True, WHITE)
            name_bg = pygame.Rect(fx - name_text.get_width()//2 - 3, fy - 25, name_text.get_width() + 6, 18)
            pygame.draw.rect(surface, (0, 0, 0, 180), name_bg, border_radius=4)
            surface.blit(name_text, (fx - name_text.get_width()//2, fy - 23))
        else:
            # Diğer ormanlar - küçük yeşil nokta
            pygame.draw.circle(surface, (30, 120, 30), (fx, fy), 5)
    
    # Bölge isimleri (küçük)
    region_labels = [
        ("Karadeniz", 0.75, 0.12),
        ("Marmara", 0.28, 0.22),
        ("Ege", 0.12, 0.45),
        ("Akdeniz", 0.45, 0.68),
        ("İç Anadolu", 0.50, 0.42),
        ("Doğu Anadolu", 0.80, 0.35),
        ("G.Doğu", 0.80, 0.62)
    ]
    
    for label, lx, ly in region_labels:
        label_x = map_x + int(lx * map_w)
        label_y = map_y + int(ly * map_h)
        label_text = font_tiny.render(label, True, (255, 255, 255, 150))
        surface.blit(label_text, (label_x - label_text.get_width()//2, label_y))


# ==================== EĞİTİCİ QUIZ SİSTEMİ ====================
class EducationalQuizManager:
    """Eğitici quiz yöneticisi - A, B, C, D bölümleri"""
    
    def __init__(self):
        from config import ALL_EDUCATIONAL_QUIZZES
        self.all_quizzes = ALL_EDUCATIONAL_QUIZZES
        self.asked_questions = {"A": [], "B": [], "C": [], "D": []}
        self.category_scores = {"A": 0, "B": 0, "C": 0, "D": 0}
    
    def get_random_question(self, category=None):
        """Rastgele bir soru getir"""
        if category and category in self.all_quizzes:
            available = [q for i, q in enumerate(self.all_quizzes[category]) 
                        if i not in self.asked_questions[category]]
            if available:
                q = random.choice(available)
                idx = self.all_quizzes[category].index(q)
                self.asked_questions[category].append(idx)
                return q
        
        # Rastgele kategori
        categories = list(self.all_quizzes.keys())
        random.shuffle(categories)
        for cat in categories:
            available = [q for i, q in enumerate(self.all_quizzes[cat]) 
                        if i not in self.asked_questions[cat]]
            if available:
                q = random.choice(available)
                idx = self.all_quizzes[cat].index(q)
                self.asked_questions[cat].append(idx)
                return q
        
        # Tüm sorular soruldu, sıfırla
        self.reset()
        return self.get_random_question(category)
    
    def record_answer(self, category, correct):
        """Cevabı kaydet"""
        if correct:
            self.category_scores[category] = self.category_scores.get(category, 0) + 1
    
    def reset(self):
        """Soruları sıfırla"""
        self.asked_questions = {"A": [], "B": [], "C": [], "D": []}
    
    def get_category_name(self, cat):
        """Kategori adını getir"""
        names = {
            "A": "Yangın Bilgi Düzeyi",
            "B": "Davranış ve Farkındalık",
            "C": "Orman Türleri",
            "D": "Ekosistem Önemi"
        }
        return names.get(cat, cat)


# Global eğitici quiz yöneticisi
edu_quiz_manager = EducationalQuizManager()


# ==================== SEVIYE ====================
class Level:
    def __init__(self, level_num, stats):
        self.level_num = level_num
        self.level_data = LEVELS[level_num]
        self.stats = stats
        self.completed = False
        self.level_score = 0
        
        self.player = Player(100, 400)
        self.collectibles = []
        self.animals = []
        self.fires = []
        self.npcs = []
        self.recycle_bin = None
        self.trash_bin = None
        
        # Zoom efekti
        self.zoom_level = 1.0
        self.zoom_target = 1.0
        self.zoom_center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.is_zooming = False
        
        self.particles = ParticleSystem()
        self.dialogue = DialogueBox()
        self.quiz = QuizBox()
        self.hud = HUD()
        
        self.clouds = [(random.randint(0, SCREEN_WIDTH), random.randint(50, 130), random.uniform(0.5, 1.0)) for _ in range(4)]
        
        # Ağaçları bölgeye özgü türlerle oluştur
        self.trees = self._create_regional_trees()
        
        self.quiz_queue = []
        self.current_quiz_index = 0
        self.dialogue_queue = []
        self.current_dialogue_index = 0
        
        self.interaction_target = None
        self.wrong_bin_message = ""
        self.wrong_bin_timer = 0
        self.anim_frame = 0
        
        self.setup_level()
    
    def _create_regional_trees(self):
        """Bölgeye özgü ağaç türleriyle ağaç listesi oluştur"""
        trees = []
        # Seviyenin ağaç türlerini al
        tree_types_detail = self.level_data.get("tree_types_detail", ["Kızılçam"])
        
        for _ in range(10):
            x = random.randint(50, SCREEN_WIDTH - 50)
            y = random.randint(260, 340)
            # Ağaç boyutu - biraz daha büyük (0.9 - 1.4 arası)
            size = random.uniform(0.9, 1.4)
            
            # Türkçe ağaç ismini seç ve koda çevir
            tree_name = random.choice(tree_types_detail)
            tree_type = TREE_NAME_TO_TYPE.get(tree_name, "pine")
            
            trees.append((x, y, size, tree_type))
        
        return trees
    
    def _get_tree_positions(self):
        """Ağaç pozisyonlarını döndür (yangın yerleştirmek için)"""
        return [(t[0], t[1]) for t in self.trees]
    
    def _add_fire_near_tree(self, intensity=60):
        """Rastgele bir ağacın yanına yangın ekle (çakışmayan)"""
        if self.trees:
            # Mevcut yangın pozisyonlarını al
            existing_fire_positions = [(f.x, f.y) for f in self.fires]
            
            # Kullanılmamış ağaçları bul
            available_trees = []
            for tree in self.trees:
                tree_x, tree_y = tree[0], tree[1]
                # Bu ağacın yakınında yangın var mı kontrol et
                is_available = True
                for fx, fy in existing_fire_positions:
                    if abs(tree_x - fx) < 100 and abs(tree_y - fy) < 100:
                        is_available = False
                        break
                if is_available:
                    available_trees.append(tree)
            
            # Uygun ağaç varsa yangın ekle
            if available_trees:
                tree = random.choice(available_trees)
                fire_x = tree[0] + random.randint(-15, 15)
                fire_y = tree[1] + random.randint(15, 35)  # Ağacın dibine
                self.fires.append(Fire(fire_x, fire_y, intensity))
    
    def setup_level(self):
        if self.level_num == 1:
            # Cam siseler
            for i in range(4):
                self.collectibles.append(Collectible(200 + i * 250, random.randint(380, 520), "glass"))
            # Sigara izmaritleri
            for i in range(2):
                self.collectibles.append(Collectible(150 + i * 400, random.randint(400, 500), "cigarette"))
            # Cop
            self.collectibles.append(Collectible(600, 450, "trash"))
            
            self.animals.append(Animal(550, 420, "rabbit"))
            self.animals.append(Animal(850, 380, "turtle"))
            # Yangını ağacın yanına yerleştir
            self._add_fire_near_tree(65)
            self.npcs.append(NPC(100, 360, "ECO-BOT M1"))
            self.recycle_bin = RecycleBin(1100, 380)
            self.trash_bin = TrashBin(1100, 480)
            
        elif self.level_num == 2:
            for i in range(3):
                self.collectibles.append(Collectible(250 + i * 280, random.randint(400, 500), "cigarette"))
            for i in range(2):
                self.collectibles.append(Collectible(180 + i * 350, random.randint(380, 480), "glass"))
            self.collectibles.append(Collectible(700, 420, "trash"))
            
            # 2 yangın (çakışmayan)
            self._add_fire_near_tree(65)
            self._add_fire_near_tree(60)
            self.animals.append(Animal(380, 460, "squirrel"))
            self.animals.append(Animal(820, 400, "rabbit"))
            self.npcs.append(NPC(80, 380, "ECO-BOT K2"))
            self.recycle_bin = RecycleBin(1080, 360)
            self.trash_bin = TrashBin(1080, 460)
            
        elif self.level_num == 3:
            for i in range(3):
                self.collectibles.append(Collectible(220 + i * 300, random.randint(400, 500), "cigarette"))
            for i in range(3):
                self.collectibles.append(Collectible(180 + i * 280, random.randint(360, 460), "glass"))
            for i in range(2):
                self.collectibles.append(Collectible(350 + i * 400, random.randint(420, 520), "trash"))
            
            # 2 yangın (çakışmayan)
            self._add_fire_near_tree(70)
            self._add_fire_near_tree(65)
            self.animals.append(Animal(320, 480, "turtle"))
            self.animals.append(Animal(650, 430, "squirrel"))
            self.animals.append(Animal(950, 460, "rabbit"))
            self.npcs.append(NPC(60, 400, "ECO-BOT A3"))
            self.recycle_bin = RecycleBin(1100, 340)
            self.trash_bin = TrashBin(1100, 440)
            
        elif self.level_num == 4:
            for i in range(2):
                self.collectibles.append(Collectible(300 + i * 400, random.randint(420, 500), "glass"))
            self.collectibles.append(Collectible(500, 450, "cigarette"))
            self.collectibles.append(Collectible(700, 480, "trash"))
            
            self.animals.append(Animal(280, 430, "squirrel"))
            self.animals.append(Animal(480, 460, "squirrel"))
            self.animals.append(Animal(680, 400, "squirrel"))
            self.animals.append(Animal(880, 480, "rabbit"))
            # Yangını ağacın yanına yerleştir
            self._add_fire_near_tree(50)
            self.npcs.append(NPC(100, 380, "ECO-BOT E4"))
            self.recycle_bin = RecycleBin(1080, 380)
            self.trash_bin = TrashBin(1080, 480)
            
        elif self.level_num == 5:
            # 3 yangın - final seviyesi (çakışmayan)
            self._add_fire_near_tree(70)
            self._add_fire_near_tree(65)
            self._add_fire_near_tree(60)
            
            self.animals.append(Animal(180, 480, "rabbit"))
            self.animals.append(Animal(420, 460, "squirrel"))
            self.animals.append(Animal(620, 500, "turtle"))
            self.animals.append(Animal(860, 430, "rabbit"))
            
            for i in range(2):
                self.collectibles.append(Collectible(200 + i * 350, random.randint(400, 480), "glass"))
            for i in range(2):
                self.collectibles.append(Collectible(300 + i * 350, random.randint(420, 500), "cigarette"))
            self.collectibles.append(Collectible(550, 460, "trash"))
            
            self.npcs.append(NPC(40, 420, "ECO-BOT F5"))
            self.recycle_bin = RecycleBin(1120, 360)
            self.trash_bin = TrashBin(1120, 460)
        
        # Soru havuzu
        self.quiz_queue = QUIZ_DATABASE.get(self.level_num, []).copy()
        random.shuffle(self.quiz_queue)
        
        # Diyalog havuzu
        self.dialogue_queue = NPC_DIALOGUES.get(self.level_num, []).copy()
        
        # Baslangic diyalogu
        self.show_intro_dialogue()
    
    def show_intro_dialogue(self):
        if self.dialogue_queue:
            npc_name = self.npcs[0].name if self.npcs else "Korucu"
            self.dialogue.show(npc_name, self.dialogue_queue[0])
            self.current_dialogue_index = 1
    
    def show_next_dialogue(self):
        if self.current_dialogue_index < len(self.dialogue_queue):
            npc_name = self.npcs[0].name if self.npcs else "Korucu"
            self.dialogue.show(npc_name, self.dialogue_queue[self.current_dialogue_index])
            self.current_dialogue_index += 1
            return True
        return False
    
    def show_quiz(self):
        # Önce seviye quizlerini göster
        if self.current_quiz_index < len(self.quiz_queue):
            q = self.quiz_queue[self.current_quiz_index]
            self.quiz.show(q["question"], q["options"], q["correct"], q.get("explanation", ""))
            self.current_quiz_index += 1
            return True
        
        # Seviye quizleri bitti, eğitici quizlerden göster
        # Her 2 etkileşimde bir eğitici quiz
        if random.random() < 0.4:
            edu_q = edu_quiz_manager.get_random_question()
            if edu_q:
                category = edu_q.get("category", "A")
                cat_name = edu_quiz_manager.get_category_name(category)
                question_with_cat = f"[{cat_name}] {edu_q['question']}"
                self.quiz.show(question_with_cat, edu_q["options"], edu_q["correct"], edu_q.get("explanation", ""))
                self.quiz.current_category = category  # Kategoriyi kaydet
                return True
        
        return False
    
    def find_nearest_interactable(self):
        player_rect = self.player.get_rect()
        player_center = (self.player.x + self.player.width//2, self.player.y + self.player.height//2)
        
        nearest = None
        nearest_dist = 80  # Etkilesim mesafesi
        
        # Toplanabilir nesneler
        for item in self.collectibles:
            if not item.collected:
                item_center = (item.x + item.size//2, item.y + item.size//2)
                dist = math.sqrt((player_center[0] - item_center[0])**2 + (player_center[1] - item_center[1])**2)
                if dist < nearest_dist:
                    nearest_dist = dist
                    nearest = ("collectible", item)
                item.highlight = dist < 80
        
        # Hayvanlar
        for animal in self.animals:
            if not animal.rescued and animal.rescue_anim == 0:
                animal_center = (animal.x + animal.width//2, animal.y + animal.height//2)
                dist = math.sqrt((player_center[0] - animal_center[0])**2 + (player_center[1] - animal_center[1])**2)
                if dist < nearest_dist:
                    nearest_dist = dist
                    nearest = ("animal", animal)
                animal.highlight = dist < 80
        
        # Geri donusum kutusu
        if self.recycle_bin:
            bin_center = (self.recycle_bin.x + self.recycle_bin.width//2, self.recycle_bin.y + self.recycle_bin.height//2)
            dist = math.sqrt((player_center[0] - bin_center[0])**2 + (player_center[1] - bin_center[1])**2)
            if dist < 90 and self.player.inventory:
                if dist < nearest_dist:
                    nearest_dist = dist
                    nearest = ("recycle_bin", self.recycle_bin)
            self.recycle_bin.highlight = dist < 90 and self.player.inventory
        
        # Cop kutusu
        if self.trash_bin:
            bin_center = (self.trash_bin.x + self.trash_bin.width//2, self.trash_bin.y + self.trash_bin.height//2)
            dist = math.sqrt((player_center[0] - bin_center[0])**2 + (player_center[1] - bin_center[1])**2)
            if dist < 90 and self.player.inventory:
                if dist < nearest_dist:
                    nearest_dist = dist
                    nearest = ("trash_bin", self.trash_bin)
            self.trash_bin.highlight = dist < 90 and self.player.inventory
        
        # NPC
        for npc in self.npcs:
            npc_center = (npc.x + npc.width//2, npc.y + npc.height//2)
            dist = math.sqrt((player_center[0] - npc_center[0])**2 + (player_center[1] - npc_center[1])**2)
            if dist < nearest_dist:
                nearest_dist = dist
                nearest = ("npc", npc)
            npc.highlight = dist < 80
        
        return nearest
    
    def handle_interaction(self):
        if not self.player.can_interact():
            return
        
        target = self.find_nearest_interactable()
        if not target:
            return
        
        target_type, obj = target
        
        if target_type == "collectible":
            if len(self.player.inventory) < self.player.max_inventory:
                if self.player.start_collect(obj):
                    obj.collected = True
                    obj.pickup_anim = 10
                    self.player.inventory.append({"type": obj.item_type, "item": obj})
                    self.hud.items_collected += 1
                    self.stats.data["items_collected"] += 1
                    self.particles.add_particle(obj.x + obj.size//2, obj.y + obj.size//2, "collect", GREEN)
                    self.hud.add_score(5)
                    
                    # Bilgi karti
                    if obj.item_type == "glass":
                        self.hud.add_knowledge_card(KNOWLEDGE_CARDS[2])
                    elif obj.item_type == "cigarette":
                        self.hud.add_knowledge_card(KNOWLEDGE_CARDS[5])
            else:
                self.hud.add_notification("Envanter dolu! Once at!", RED)
        
        elif target_type == "animal":
            obj.start_rescue()
            self.hud.animals_rescued += 1
            self.stats.data["animals_rescued"] += 1
            self.hud.add_score(POINTS_ANIMAL_RESCUE)
            self.particles.add_particle(obj.x + obj.width//2, obj.y, "sparkle", YELLOW)
            self.hud.add_knowledge_card(KNOWLEDGE_CARDS[7])
            self.player.action_cooldown = 30
            
            # Quiz goster
            if random.random() < 0.5:
                self.show_quiz()
        
        elif target_type == "recycle_bin":
            deposited = False
            wrong_items = []
            for inv_item in self.player.inventory[:]:
                if obj.can_accept(inv_item["type"]):
                    obj.deposit()
                    self.player.inventory.remove(inv_item)
                    self.hud.add_score(POINTS_ECO_ACTION)
                    self.stats.data["recycled_items"] += 1
                    deposited = True
                    self.particles.add_particle(obj.x + obj.width//2, obj.y, "sparkle", GREEN)
                else:
                    wrong_items.append(inv_item["type"])
            
            if wrong_items:
                self.wrong_bin_message = "Cam disindakiler cop kutusuna!"
                self.wrong_bin_timer = 90
            
            if deposited:
                self.hud.add_notification("Geri donusum!", GREEN)
                if random.random() < 0.4:
                    self.show_quiz()
            
            self.player.action_cooldown = 20
        
        elif target_type == "trash_bin":
            deposited = False
            wrong_items = []
            for inv_item in self.player.inventory[:]:
                if obj.can_accept(inv_item["type"]):
                    obj.deposit()
                    self.player.inventory.remove(inv_item)
                    self.hud.add_score(15)
                    self.stats.data["trashed_items"] += 1
                    deposited = True
                    self.particles.add_particle(obj.x + obj.width//2, obj.y, "sparkle", GRAY)
                else:
                    wrong_items.append(inv_item["type"])
            
            if wrong_items:
                self.wrong_bin_message = "Cam geri donusume!"
                self.wrong_bin_timer = 90
            
            if deposited:
                self.hud.add_notification("Cop atildi!", GRAY)
            
            self.player.action_cooldown = 20
        
        elif target_type == "npc":
            obj.talked_count += 1
            if self.show_next_dialogue():
                pass
            elif self.current_quiz_index < len(self.quiz_queue):
                self.show_quiz()
            else:
                self.dialogue.show(obj.name, "Aferin! Gorevlerine devam et!")
            self.player.action_cooldown = 30
        
    def update(self, keys, events):
        # Yanlis kutu mesaji
        if self.wrong_bin_timer > 0:
            self.wrong_bin_timer -= 1
        
        # Diyalog
        if self.dialogue.active:
            self.dialogue.update()
            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key in [pygame.K_SPACE, pygame.K_RETURN, pygame.K_e]:
                        self.dialogue.skip()
            return
        
        # Quiz
        if self.quiz.active:
            mouse_pos = get_scaled_mouse_pos()
            self.quiz.update(mouse_pos)
            for event in events:
                if event.type == pygame.KEYDOWN:
                    result = None
                    if event.key == pygame.K_1:
                        result = self.quiz.select(0)
                    elif event.key == pygame.K_2:
                        result = self.quiz.select(1)
                    elif event.key == pygame.K_3:
                        result = self.quiz.select(2)
                    
                    if result is not None:
                        if result:
                            self.hud.add_score(POINTS_CORRECT_ANSWER)
                            self.hud.correct_answers += 1
                            self.stats.data["correct_answers"] += 1
                        else:
                            self.hud.add_score(POINTS_WRONG_ANSWER, combo_eligible=False)
                            self.hud.wrong_answers += 1
                            self.stats.data["wrong_answers"] += 1
                
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    for i in range(len(self.quiz.options)):
                        box_rect = pygame.Rect(SCREEN_WIDTH // 2 - 400, SCREEN_HEIGHT // 2 - 250, 800, 500)
                        opt_rect = pygame.Rect(box_rect.x + 50, box_rect.y + 180 + i * 75, 700, 60)
                        if opt_rect.collidepoint(mouse_pos):
                            result = self.quiz.select(i)
                            if result is not None:
                                if result:
                                    self.hud.add_score(POINTS_CORRECT_ANSWER)
                                    self.hud.correct_answers += 1
                                    self.stats.data["correct_answers"] += 1
                                else:
                                    self.hud.add_score(POINTS_WRONG_ANSWER, combo_eligible=False)
                                    self.hud.wrong_answers += 1
                                    self.stats.data["wrong_answers"] += 1
            return
        
        # Bilgi kartlari
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_TAB:
                    self.hud.show_cards = not self.hud.show_cards
                elif event.key == pygame.K_ESCAPE:
                    self.hud.show_cards = False
                elif event.key == pygame.K_e:
                    self.handle_interaction()
        
        if self.hud.show_cards:
            return
        
        # Oyuncu
        self.player.update(keys)
        
        # Etkilesim hedefini bul
        self.find_nearest_interactable()
        
        # Animasyon frame
        self.anim_frame += 0.05
        
        # Zoom guncelleme
        if self.is_zooming:
            zoom_speed = 0.05
            if abs(self.zoom_level - self.zoom_target) < zoom_speed:
                self.zoom_level = self.zoom_target
                if self.zoom_target == 1.0:
                    self.is_zooming = False
            elif self.zoom_level < self.zoom_target:
                self.zoom_level += zoom_speed
            else:
                self.zoom_level -= zoom_speed
        
        # Parcaciklar
        self.particles.update()
        if random.random() < 0.015:
            self.particles.add_particle(random.randint(0, SCREEN_WIDTH), -10, "leaf")
        
        # Bulutlar
        for i, (x, y, size) in enumerate(self.clouds):
            self.clouds[i] = ((x + 0.2) % (SCREEN_WIDTH + 150), y, size)
        
        # Nesneler
        for item in self.collectibles:
            item.update()
        
        for animal in self.animals:
            animal.update()
        
        if self.recycle_bin:
            self.recycle_bin.update()
        if self.trash_bin:
            self.trash_bin.update()
        
        for npc in self.npcs:
            npc.update()
        
        # Yanginlar - oyuncu yakininda olmali
        player_center = (self.player.x + self.player.width//2, self.player.y + self.player.height//2)
        for fire in self.fires:
            fire.update()
            if not fire.extinguished:
                # Oyuncu yangina yakin mi kontrol et
                fire_center = (fire.x + fire.size//2, fire.y + fire.size//2)
                dist_to_fire = math.sqrt((player_center[0] - fire_center[0])**2 + (player_center[1] - fire_center[1])**2)
                
                mouse_buttons = pygame.mouse.get_pressed()
                if mouse_buttons[0]:
                    mouse_pos = get_scaled_mouse_pos()
                    fire_rect = fire.get_rect()
                    # Hem mouse yanginda hem de oyuncu yakin olmali (150 piksel)
                    if fire_rect.inflate(20, 20).collidepoint(mouse_pos) and dist_to_fire < 180:
                        if fire.extinguish(2):
                            self.hud.fires_extinguished += 1
                            self.stats.data["fires_extinguished"] += 1
                            self.hud.add_score(POINTS_FIRE_EXTINGUISH)
                            self.hud.add_knowledge_card(KNOWLEDGE_CARDS[3])
                            # Quiz
                            if random.random() < 0.6:
                                self.show_quiz()
                        self.particles.add_particle(mouse_pos[0], mouse_pos[1], "water")
                    elif fire_rect.inflate(20, 20).collidepoint(mouse_pos) and dist_to_fire >= 180:
                        # Cok uzakta uyarisi
                        if not hasattr(self, '_fire_warning_timer') or self._fire_warning_timer <= 0:
                            self.hud.add_notification("Yangina yaklas!", ORANGE)
                            self._fire_warning_timer = 60
                
                # Uyari timer
                if hasattr(self, '_fire_warning_timer') and self._fire_warning_timer > 0:
                    self._fire_warning_timer -= 1
        
        # HUD
        self.hud.update()
        self.level_score = self.hud.score
        
        # Tamamlama kontrolu
        self.check_completion()
    
    def check_completion(self):
        all_collected = all(item.collected for item in self.collectibles)
        all_fires_out = all(fire.extinguished for fire in self.fires)
        
        if all_collected and all_fires_out:
            # Tum atiklar atildi mi?
            if not self.player.inventory:
                self.completed = True
                all_animals = all(animal.rescued for animal in self.animals)
                if all_animals and self.hud.wrong_answers == 0:
                    self.hud.add_score(POINTS_PERFECT_LEVEL)
                    self.stats.data["perfect_levels"] += 1
    
    def draw(self, surface):
        # Seviyeye ozel renkler
        sky_colors = self.level_data.get("sky_colors", [SKY_TOP, SKY_BOTTOM])
        mountain_color = self.level_data.get("mountain_color", (100, 130, 100))
        ground_color = self.level_data.get("ground_color", (100, 80, 60))
        tree_type = self.level_data.get("tree_type", "pine")
        special = self.level_data.get("special_feature", "")
        
        # Gokyuzu - seviyeye ozel
        draw_gradient_rect(surface, sky_colors[0], sky_colors[1], pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT // 2))
        
        # Ozel efektler - duman (level 5)
        if special == "emergency":
            # Dumanli gokyuzu
            for i in range(5):
                smoke_x = (i * 300 + self.anim_frame * 20) % (SCREEN_WIDTH + 200) - 100
                pygame.draw.ellipse(surface, (150, 120, 100, 80), (smoke_x, 30 + i * 20, 200, 80))
        
        # Daglar - seviyeye ozel renk
        draw_mountain(surface, -50, 280, 380, 180, mountain_color)
        draw_mountain(surface, 180, 300, 320, 160, tuple(c + 20 for c in mountain_color))
        draw_mountain(surface, 480, 260, 450, 200, tuple(max(0, c - 10) for c in mountain_color))
        draw_mountain(surface, 880, 280, 380, 180, tuple(c + 10 for c in mountain_color))
        
        # Bulutlar
        for x, y, size in self.clouds:
            if special == "emergency":
                # Dumanli bulutlar
                pygame.draw.circle(surface, (180, 150, 130), (int(x), int(y)), int(35 * size))
            else:
                draw_cloud(surface, int(x), int(y), size)
        
        # Ozel: Ruzgar efekti (level 2)
        if special == "windy":
            for i in range(8):
                wind_x = (i * 200 + self.anim_frame * 50) % (SCREEN_WIDTH + 100) - 50
                wind_y = 150 + i * 30
                pygame.draw.line(surface, (200, 200, 200, 100), (wind_x, wind_y), (wind_x + 40, wind_y - 5), 1)
        
        # Zemin - Türkiye haritası kabartmalı
        ground_rect = pygame.Rect(0, 280, SCREEN_WIDTH, SCREEN_HEIGHT - 280)
        
        # Mini Türkiye haritası zeminde (sol alt köşe)
        mini_map_rect = pygame.Rect(10, SCREEN_HEIGHT - 160, 200, 120)
        draw_turkey_map_ground(surface, mini_map_rect, self.level_num, self.anim_frame)
        
        # Ana zemin gradyanı
        draw_gradient_rect(surface, self.level_data["bg_colors"][0], self.level_data["bg_colors"][1], ground_rect)
        
        # Ozel: Deniz (level 1 - Akdeniz)
        if special == "beach":
            # Deniz
            sea_rect = pygame.Rect(0, 280, SCREEN_WIDTH, 40)
            pygame.draw.rect(surface, (50, 150, 200), sea_rect)
            # Dalgalar
            for i in range(0, SCREEN_WIDTH, 60):
                wave_y = 290 + math.sin(self.anim_frame * 0.5 + i * 0.05) * 5
                pygame.draw.arc(surface, (100, 200, 255), (i, wave_y, 50, 20), 0, math.pi, 2)
            # Kum
            pygame.draw.rect(surface, (220, 200, 150), (0, 310, SCREEN_WIDTH, 30))
        
        # Ozel: Elektrik direkleri (level 3)
        if special == "powerlines":
            for px in [200, 600, 1000]:
                # Direk
                pygame.draw.rect(surface, (80, 60, 40), (px, 180, 8, 150))
                pygame.draw.rect(surface, (80, 60, 40), (px - 20, 185, 48, 6))
                # Kablolar
                if px < 1000:
                    pygame.draw.line(surface, (40, 40, 40), (px + 4, 188), (px + 400, 188), 2)
                # Kivilcim efekti
                if random.random() < 0.02:
                    spark_x = px + random.randint(-5, 5)
                    spark_y = 185 + random.randint(-3, 3)
                    pygame.draw.circle(surface, YELLOW, (spark_x, spark_y), 3)
        
        # Cim - seviyeye gore farkli
        grass_color = DARK_GREEN if special != "emergency" else (60, 50, 30)
        for i in range(0, SCREEN_WIDTH, 20):
            gh = random.randint(6, 18)
            pygame.draw.line(surface, grass_color, (i, 280 if special != "beach" else 340), 
                           (i + random.randint(-2, 2), (280 if special != "beach" else 340) - gh), 2)
        
        # Agaclar (arka) - her ağacın kendi türü var
        for tree_data in sorted(self.trees, key=lambda t: t[1])[:5]:
            x, y, size, t_type = tree_data
            draw_tree(surface, x, y, size, t_type)
        
        # Kutular
        if self.recycle_bin:
            self.recycle_bin.draw(surface)
        if self.trash_bin:
            self.trash_bin.draw(surface)
        
        # Toplanabilir nesneler
        for item in self.collectibles:
            item.draw(surface)
        
        # Yanginlar
        for fire in self.fires:
            fire.draw(surface)
        
        # Hayvanlar
        for animal in self.animals:
            animal.draw(surface)
        
        # NPC (ECO-BOT yardımcı robot - oyun içinde kalacak)
        for npc in self.npcs:
            npc.draw(surface)
        
        # Agaclar (on) - her ağacın kendi türü var
        for tree_data in sorted(self.trees, key=lambda t: t[1])[5:]:
            x, y, size, t_type = tree_data
            draw_tree(surface, x, y, size, t_type)
        
        # Oyuncu
        self.player.draw(surface)
        
        # Parcaciklar
        self.particles.draw(surface)
        
        # Su sikma
        mouse_buttons = pygame.mouse.get_pressed()
        if mouse_buttons[0] and not self.dialogue.active and not self.quiz.active:
            mouse_pos = get_scaled_mouse_pos()
            # Su damlalari
            for _ in range(3):
                dx = mouse_pos[0] + random.randint(-12, 12)
                dy = mouse_pos[1] + random.randint(-12, 12)
                pygame.draw.circle(surface, BLUE, (dx, dy), random.randint(2, 5))
            # Nisan
            pygame.draw.circle(surface, (100, 200, 255), mouse_pos, 15, 2)
            pygame.draw.circle(surface, (100, 200, 255), mouse_pos, 5)
        
        # Yanlis kutu mesaji
        if self.wrong_bin_timer > 0:
            msg_bg = pygame.Rect(SCREEN_WIDTH//2 - 200, SCREEN_HEIGHT - 280, 400, 40)
            pygame.draw.rect(surface, (200, 50, 50), msg_bg, border_radius=20)
            msg_text = font_small.render(self.wrong_bin_message, True, WHITE)
            surface.blit(msg_text, (msg_bg.centerx - msg_text.get_width()//2, msg_bg.centery - msg_text.get_height()//2))
        
        # HUD
        self.hud.draw(surface, f"{self.level_data['name']} - {self.level_data['region']}")
        
        # Diyalog
        self.dialogue.draw(surface)
        
        # Quiz
        self.quiz.draw(surface)
        
        # Kontrol ipuclari
        if not self.dialogue.active and not self.quiz.active and not self.hud.show_cards:
            hints_bg = pygame.Rect(5, SCREEN_HEIGHT - 95, 200, 90)
            pygame.draw.rect(surface, (0, 0, 0, 150), hints_bg, border_radius=10)
            hints = ["WASD: Hareket", "E: Etkilesim/Topla", "Sol Tik: Su sik", "TAB: Bilgi kartlari"]
            for i, hint in enumerate(hints):
                hint_text = font_tiny.render(hint, True, WHITE)
                surface.blit(hint_text, (15, SCREEN_HEIGHT - 90 + i * 22))
        
        # Zoom efekti - artık harita modunda kullanılıyor
        if False:  # self.zoom_level > 1.0:
            cx, cy = self.zoom_center
            
            # Buyutec boyutu
            mag_radius = 120  # Buyutec cami yarıcapi
            zoom_factor = 2.0  # Buyutme orani
            
            # Buyutulecek alani surface'den kes
            src_radius = int(mag_radius / zoom_factor)
            src_x = max(0, cx - src_radius)
            src_y = max(0, cy - src_radius)
            src_w = min(src_radius * 2, SCREEN_WIDTH - src_x)
            src_h = min(src_radius * 2, SCREEN_HEIGHT - src_y)
            
            if src_w > 0 and src_h > 0:
                # Kaynak alani al
                src_rect = pygame.Rect(src_x, src_y, src_w, src_h)
                src_surface = surface.subsurface(src_rect).copy()
                
                # Buyut
                zoomed_w = int(src_w * zoom_factor)
                zoomed_h = int(src_h * zoom_factor)
                zoomed_surface = pygame.transform.scale(src_surface, (zoomed_w, zoomed_h))
                
                # Daire maskesi olustur
                mask_surface = pygame.Surface((mag_radius * 2, mag_radius * 2), pygame.SRCALPHA)
                pygame.draw.circle(mask_surface, (255, 255, 255, 255), (mag_radius, mag_radius), mag_radius)
                
                # Buyutulmus goruntunun ortasini al
                crop_x = (zoomed_w - mag_radius * 2) // 2
                crop_y = (zoomed_h - mag_radius * 2) // 2
                crop_x = max(0, crop_x)
                crop_y = max(0, crop_y)
                
                # Buyutulmus goruntuyu kirp
                final_surface = pygame.Surface((mag_radius * 2, mag_radius * 2), pygame.SRCALPHA)
                final_surface.blit(zoomed_surface, (-crop_x, -crop_y))
                
                # Maskeyi uygula
                final_surface.blit(mask_surface, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
                
                # Karartma overlay
                overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                overlay.fill((0, 0, 0, int(180 * min(1.0, (self.zoom_level - 1.0) / 0.3))))
                # Buyutec alanini seffaf yap
                pygame.draw.circle(overlay, (0, 0, 0, 0), (cx, cy), mag_radius + 5)
                surface.blit(overlay, (0, 0))
                
                # Buyutulmus goruntuyu ciz
                surface.blit(final_surface, (cx - mag_radius, cy - mag_radius))
                
                # Cam parlama efekti
                glare_surf = pygame.Surface((mag_radius * 2, mag_radius * 2), pygame.SRCALPHA)
                pygame.draw.arc(glare_surf, (255, 255, 255, 60), 
                              (20, 20, mag_radius, mag_radius), 0.5, 2.2, 8)
                surface.blit(glare_surf, (cx - mag_radius, cy - mag_radius))
            
            # Buyutec cercevesi (altin rengi)
            frame_color = (200, 170, 80)
            pygame.draw.circle(surface, (100, 80, 40), (cx, cy), mag_radius + 8, 10)
            pygame.draw.circle(surface, frame_color, (cx, cy), mag_radius + 5, 6)
            pygame.draw.circle(surface, (240, 220, 150), (cx, cy), mag_radius + 2, 2)
            
            # Buyutec sapi
            handle_angle = 0.785  # 45 derece
            handle_start_x = cx + int((mag_radius + 5) * math.cos(handle_angle))
            handle_start_y = cy + int((mag_radius + 5) * math.sin(handle_angle))
            handle_end_x = handle_start_x + 70
            handle_end_y = handle_start_y + 70
            
            # Sap golge
            pygame.draw.line(surface, (60, 40, 20), 
                           (handle_start_x + 3, handle_start_y + 3), 
                           (handle_end_x + 3, handle_end_y + 3), 16)
            # Sap ana
            pygame.draw.line(surface, (120, 90, 50), 
                           (handle_start_x, handle_start_y), 
                           (handle_end_x, handle_end_y), 14)
            pygame.draw.line(surface, (160, 130, 70), 
                           (handle_start_x, handle_start_y), 
                           (handle_end_x, handle_end_y), 10)
            # Sap parlama
            pygame.draw.line(surface, (200, 170, 100), 
                           (handle_start_x + 2, handle_start_y - 2), 
                           (handle_end_x + 2, handle_end_y - 2), 3)


# ==================== ANA OYUN ====================
class Game:
    def __init__(self):
        self.state = "menu"
        self.current_level = None
        self.selected_level = 1
        self.stats = Statistics()
        self.unlocked_levels = self.calculate_unlocked_levels()
        
        self.menu_anim = 0
        self.particles = ParticleSystem()
        
        self.menu_buttons = [
            Button(SCREEN_WIDTH // 2 - 150, 360, 300, 55, "OYUNA BASLA", GREEN, DARK_GREEN),
            Button(SCREEN_WIDTH // 2 - 150, 430, 300, 55, "ISTATISTIKLER", BLUE, DARK_BLUE),
            Button(SCREEN_WIDTH // 2 - 150, 500, 300, 55, "NASIL OYNANIR", ORANGE, (200, 100, 0)),
            Button(SCREEN_WIDTH // 2 - 150, 570, 300, 55, "CIKIS", RED, DARK_RED)
        ]
        
        self.show_tutorial = False
        self.show_stats = False
        self.confirm_reset = False
        
        # Harita modu değişkenleri
        self.map_mode_data = None
    
    def calculate_unlocked_levels(self):
        unlocked = [1]
        total = self.stats.data["high_score"]
        for level_num, level_data in LEVELS.items():
            if total >= level_data["unlock_score"] and level_num not in unlocked:
                unlocked.append(level_num)
        return sorted(unlocked)
    
    def run(self):
        global screen
        running = True
        while running:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.stats.save()
                    running = False
                # F11 tam ekran
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_F11:
                        screen = toggle_fullscreen()
            
            keys = pygame.key.get_pressed()
            # Olceklenmis mouse pozisyonu kullan
            mouse_pos = get_scaled_mouse_pos()
            
            if self.state == "menu":
                self.update_menu(events, mouse_pos)
                self.draw_menu()
            elif self.state == "map_mode":
                self.update_map_mode(events, mouse_pos, keys)
                self.draw_map_mode()
            elif self.state == "level_select":
                self.update_level_select(events, mouse_pos)
                self.draw_level_select()
            elif self.state == "gameplay":
                self.update_gameplay(keys, events)
                self.draw_gameplay()
            elif self.state == "results":
                self.update_results(events, mouse_pos)
                self.draw_results()
            
            # game_surface'i ekrana olcekleyerek ciz
            render_to_screen()
            pygame.display.flip()
            clock.tick(FPS)
        
        pygame.quit()
        sys.exit()
    
    def update_menu(self, events, mouse_pos):
        self.menu_anim += 0.02
        
        if random.random() < 0.02:
            self.particles.add_particle(random.randint(0, SCREEN_WIDTH), -10, "leaf")
        self.particles.update()
        
        for button in self.menu_buttons:
            button.update(mouse_pos)
        
        for event in events:
            if self.menu_buttons[0].is_clicked(event):
                # Oyuna Başla - Harita moduna geç
                self.state = "map_mode"
                self.init_map_mode()
            elif self.menu_buttons[1].is_clicked(event):
                self.show_stats = not self.show_stats
                self.show_tutorial = False
            elif self.menu_buttons[2].is_clicked(event):
                self.show_tutorial = not self.show_tutorial
                self.show_stats = False
            elif self.menu_buttons[3].is_clicked(event):
                self.stats.save()
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.show_tutorial = False
                self.show_stats = False
                self.confirm_reset = False
            
            # Sifirlama butonu tiklama
            if self.show_stats and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                panel = pygame.Rect(120, 60, SCREEN_WIDTH - 240, SCREEN_HEIGHT - 120)
                reset_btn = pygame.Rect(panel.centerx - 100, panel.bottom - 75, 200, 40)
                if reset_btn.collidepoint(mouse_pos):
                    if hasattr(self, 'confirm_reset') and self.confirm_reset:
                        self.stats.reset()
                        self.unlocked_levels = self.calculate_unlocked_levels()
                        self.confirm_reset = False
                    else:
                        self.confirm_reset = True
    
    def draw_menu(self):
        draw_gradient_rect(game_surface, (20, 60, 20), (40, 100, 40), pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        # Agaclar
        for i in range(7):
            x = i * 200 - 50
            y = SCREEN_HEIGHT - 80 + math.sin(self.menu_anim + i) * 8
            draw_tree(game_surface, x, y, 1.4)
        
        self.particles.draw(game_surface)
        
        # Baslik
        title_y = 80 + math.sin(self.menu_anim * 2) * 6
        
        # Golge
        shadow = font_large.render("ORMAN KORUYUCULARI", True, (0, 40, 0))
        game_surface.blit(shadow, (SCREEN_WIDTH // 2 - shadow.get_width()//2 + 4, title_y + 4))
        
        # Ana baslik
        title = font_large.render("ORMAN KORUYUCULARI", True, YELLOW)
        game_surface.blit(title, (SCREEN_WIDTH // 2 - title.get_width()//2, title_y))
        
        # Alt baslik
        subtitle = font_medium.render("Genc Orman Gonulluleri Birligi", True, WHITE)
        game_surface.blit(subtitle, (SCREEN_WIDTH // 2 - subtitle.get_width()//2, title_y + 70))
        
        # Hikaye
        story = [
            "Turkiye'de artan orman yanginlari nedeniyle",
            "Genc Orman Gonulluleri Birligi kuruldu.",
            "Sen de bu birlige katil, ormanlari koru!"
        ]
        for i, line in enumerate(story):
            text = font_tiny.render(line, True, LIGHT_GRAY)
            game_surface.blit(text, (SCREEN_WIDTH // 2 - text.get_width()//2, 210 + i * 25))
        
        # Rutbe
        rank = self.stats.get_rank()
        rank_bg = pygame.Rect(SCREEN_WIDTH // 2 - 150, 300, 300, 40)
        pygame.draw.rect(game_surface, (0, 60, 0), rank_bg, border_radius=20)
        rank_text = font_small.render(f"Rutbe: {rank['title']}", True, rank["color"])
        game_surface.blit(rank_text, (rank_bg.centerx - rank_text.get_width()//2, rank_bg.centery - rank_text.get_height()//2))
        
        # Butonlar
        for button in self.menu_buttons:
            button.draw(game_surface)
        
        if self.show_tutorial:
            self.draw_tutorial()
        if self.show_stats:
            self.draw_stats_panel()
    
    def draw_tutorial(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 230))
        game_surface.blit(overlay, (0, 0))
        
        panel = pygame.Rect(60, 50, SCREEN_WIDTH - 120, SCREEN_HEIGHT - 100)
        pygame.draw.rect(game_surface, CREAM, panel, border_radius=20)
        pygame.draw.rect(game_surface, DARK_GREEN, panel, 5, border_radius=20)
        
        title = font_large.render("NASIL OYNANIR?", True, DARK_GREEN)
        game_surface.blit(title, (panel.centerx - title.get_width()//2, panel.y + 15))
        
        instructions = [
            ("HAREKET", "WASD veya Ok tuslari ile hareket et", GREEN),
            ("TOPLAMA", "E tusu ile nesneleri topla (uzerinden gecme!)", BLUE),
            ("ATMA", "Cam -> Yesil kutu | Sigara/Cop -> Gri kutu", ORANGE),
            ("YANGIN", "Sol tikla yanginlara su sik", RED),
            ("HAYVAN", "E tusu ile hayvanlari kurtar", YELLOW),
            ("NPC", "E tusu ile korucu ile konus, sorulari cevapla", DARK_GREEN),
            ("KARTLAR", "TAB ile bilgi kartlarini gor", LIGHT_BLUE),
            ("COMBO", "Arka arkaya dogru islemler combo yapar!", ORANGE)
        ]
        
        for i, (key, desc, color) in enumerate(instructions):
            y = panel.y + 85 + i * 58
            # Anahtar kutusu
            key_rect = pygame.Rect(panel.x + 30, y, 130, 45)
            pygame.draw.rect(game_surface, color, key_rect, border_radius=10)
            key_text = font_small.render(key, True, WHITE)
            game_surface.blit(key_text, (key_rect.centerx - key_text.get_width()//2, key_rect.centery - key_text.get_height()//2))
            # Aciklama
            desc_text = font_small.render(desc, True, BLACK)
            game_surface.blit(desc_text, (panel.x + 180, y + 10))
        
        # Amac
        goal_bg = pygame.Rect(panel.x + 30, panel.bottom - 80, panel.width - 60, 50)
        pygame.draw.rect(game_surface, DARK_GREEN, goal_bg, border_radius=25)
        goal_text = font_small.render("AMAC: Atiklaritopla, dogru kutuya at, yanginlari sondur, hayvanlari kurtar!", True, WHITE)
        game_surface.blit(goal_text, (goal_bg.centerx - goal_text.get_width()//2, goal_bg.centery - goal_text.get_height()//2))
        
        close = font_tiny.render("Kapatmak icin ESC", True, GRAY)
        game_surface.blit(close, (panel.centerx - close.get_width()//2, panel.bottom - 25))
    
    def draw_stats_panel(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 230))
        game_surface.blit(overlay, (0, 0))
        
        panel = pygame.Rect(120, 60, SCREEN_WIDTH - 240, SCREEN_HEIGHT - 120)
        pygame.draw.rect(game_surface, CREAM, panel, border_radius=20)
        pygame.draw.rect(game_surface, DARK_GREEN, panel, 5, border_radius=20)
        
        title = font_large.render("ISTATISTIKLER", True, DARK_GREEN)
        game_surface.blit(title, (panel.centerx - title.get_width()//2, panel.y + 15))
        
        stats_list = [
            ("Toplam Puan", str(self.stats.data["total_score"]), YELLOW),
            ("En Yuksek Puan", str(self.stats.data["high_score"]), ORANGE),
            ("Kurtarilan Hayvanlar", str(self.stats.data["animals_rescued"]), GREEN),
            ("Sondurulen Yanginlar", str(self.stats.data["fires_extinguished"]), RED),
            ("Toplanan Atiklar", str(self.stats.data["items_collected"]), BLUE),
            ("Geri Donusum", str(self.stats.data.get("recycled_items", 0)), GREEN),
            ("Dogru Cevaplar", str(self.stats.data["correct_answers"]), GREEN),
            ("Yanlis Cevaplar", str(self.stats.data["wrong_answers"]), RED),
            ("En Yuksek Combo", str(self.stats.data.get("max_combo", 0)), ORANGE),
            ("Oyun Sayisi", str(self.stats.data["games_played"]), GRAY),
            ("Toplam Sure", self.stats.format_playtime(), LIGHT_BLUE),
            ("Tamamlanan Seviye", str(self.stats.data.get("levels_completed", 0)), GREEN)
        ]
        
        for i, (label, value, color) in enumerate(stats_list):
            col = i % 2
            row = i // 2
            x = panel.x + 40 + col * (panel.width // 2 - 20)
            y = panel.y + 80 + row * 50
            
            stat_rect = pygame.Rect(x, y, panel.width // 2 - 60, 42)
            pygame.draw.rect(game_surface, WHITE, stat_rect, border_radius=10)
            pygame.draw.rect(game_surface, color, stat_rect, 2, border_radius=10)
            
            label_text = font_tiny.render(label, True, DARK_GRAY)
            game_surface.blit(label_text, (stat_rect.x + 15, stat_rect.centery - 8))
            
            value_text = font_medium.render(value, True, color)
            game_surface.blit(value_text, (stat_rect.right - value_text.get_width() - 15, stat_rect.centery - value_text.get_height()//2))
        
        # Rutbe
        rank = self.stats.get_rank()
        rank_bg = pygame.Rect(panel.centerx - 180, panel.bottom - 130, 360, 45)
        pygame.draw.rect(game_surface, rank["color"], rank_bg, border_radius=22)
        rank_text = font_medium.render(f"RUTBE: {rank['title']}", True, WHITE)
        game_surface.blit(rank_text, (rank_bg.centerx - rank_text.get_width()//2, rank_bg.centery - rank_text.get_height()//2))
        
        # Sifirlama butonu
        reset_btn = pygame.Rect(panel.centerx - 100, panel.bottom - 75, 200, 40)
        reset_hovered = reset_btn.collidepoint(get_scaled_mouse_pos())
        
        if hasattr(self, 'confirm_reset') and self.confirm_reset:
            # Onay modu - kirmizi yanip sonen
            flash = abs(math.sin(self.menu_anim * 5)) * 50
            pygame.draw.rect(game_surface, (200 + int(flash), 30, 30), reset_btn, border_radius=20)
            pygame.draw.rect(game_surface, YELLOW, reset_btn, 3, border_radius=20)
            reset_text = font_small.render("EMIN MISIN?", True, WHITE)
        else:
            pygame.draw.rect(game_surface, (180, 50, 50) if reset_hovered else (140, 40, 40), reset_btn, border_radius=20)
            pygame.draw.rect(game_surface, WHITE, reset_btn, 2, border_radius=20)
            reset_text = font_small.render("SIFIRLA", True, WHITE)
        game_surface.blit(reset_text, (reset_btn.centerx - reset_text.get_width()//2, reset_btn.centery - reset_text.get_height()//2))
        
        close = font_tiny.render("Kapatmak icin ESC", True, GRAY)
        game_surface.blit(close, (panel.centerx - close.get_width()//2, panel.bottom - 25))
    
    def update_level_select(self, events, mouse_pos):
        for event in events:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.state = "menu"
            
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for i in range(1, 6):
                    btn_x = 130 + ((i - 1) % 3) * 360
                    btn_y = 220 + ((i - 1) // 3) * 200
                    btn_rect = pygame.Rect(btn_x, btn_y, 300, 160)
                    
                    if btn_rect.collidepoint(mouse_pos) and i in self.unlocked_levels:
                        self.selected_level = i
                        self.current_level = Level(i, self.stats)
                        self.stats.data["games_played"] += 1
                        self.state = "gameplay"
                
                back_rect = pygame.Rect(40, 40, 120, 45)
                if back_rect.collidepoint(mouse_pos):
                    self.state = "menu"
    
    def draw_level_select(self):
        draw_gradient_rect(game_surface, (25, 65, 25), (45, 105, 45), pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        title = font_large.render("SEVIYE SEC", True, WHITE)
        game_surface.blit(title, (SCREEN_WIDTH // 2 - title.get_width()//2, 60))
        
        score_text = font_medium.render(f"Toplam Puan: {self.stats.data['high_score']}", True, YELLOW)
        game_surface.blit(score_text, (SCREEN_WIDTH // 2 - score_text.get_width()//2, 130))
        
        for i in range(1, 6):
            level_data = LEVELS[i]
            btn_x = 130 + ((i - 1) % 3) * 360
            btn_y = 220 + ((i - 1) // 3) * 200
            btn_rect = pygame.Rect(btn_x, btn_y, 300, 160)
            
            is_unlocked = i in self.unlocked_levels
            is_hovered = btn_rect.collidepoint(get_scaled_mouse_pos()) and is_unlocked
            
            # Golge
            shadow = btn_rect.copy()
            shadow.x += 5
            shadow.y += 5
            pygame.draw.rect(game_surface, (0, 0, 0, 100), shadow, border_radius=15)
            
            # Arka plan
            if is_unlocked:
                color = (0, 140, 0) if is_hovered else (0, 100, 0)
            else:
                color = (60, 60, 60)
            
            pygame.draw.rect(game_surface, color, btn_rect, border_radius=15)
            pygame.draw.rect(game_surface, WHITE if is_unlocked else GRAY, btn_rect, 3, border_radius=15)
            
            # Seviye numarasi
            num_circle = pygame.Rect(btn_rect.x + 15, btn_rect.y + 15, 50, 50)
            pygame.draw.circle(game_surface, WHITE if is_unlocked else DARK_GRAY, num_circle.center, 25)
            num_text = font_large.render(str(i), True, color)
            game_surface.blit(num_text, (num_circle.centerx - num_text.get_width()//2, num_circle.centery - num_text.get_height()//2))
            
            # Seviye adi
            name_text = font_medium.render(level_data["name"], True, WHITE if is_unlocked else GRAY)
            game_surface.blit(name_text, (btn_rect.x + 75, btn_rect.y + 20))
            
            # Bolge
            region_text = font_small.render(level_data["region"], True, YELLOW if is_unlocked else DARK_GRAY)
            game_surface.blit(region_text, (btn_rect.x + 75, btn_rect.y + 55))
            
            # Aciklama
            desc_text = font_tiny.render(level_data["description"][:35] + "...", True, LIGHT_GRAY if is_unlocked else DARK_GRAY)
            game_surface.blit(desc_text, (btn_rect.x + 15, btn_rect.y + 95))
            
            # En iyi skor
            best = self.stats.data["best_level_scores"].get(str(i), 0)
            best_text = font_small.render(f"En iyi: {best}", True, LIGHT_GREEN if is_unlocked else DARK_GRAY)
            game_surface.blit(best_text, (btn_rect.x + 15, btn_rect.y + 125))
            
            # Kilit
            if not is_unlocked:
                lock_text = font_small.render(f"Gerekli: {level_data['unlock_score']} puan", True, RED)
                game_surface.blit(lock_text, (btn_rect.x + 120, btn_rect.y + 125))
        
        # Geri butonu
        back_rect = pygame.Rect(40, 40, 120, 45)
        is_back_hovered = back_rect.collidepoint(get_scaled_mouse_pos())
        pygame.draw.rect(game_surface, (180, 50, 50) if is_back_hovered else (140, 40, 40), back_rect, border_radius=10)
        back_text = font_small.render("GERI", True, WHITE)
        game_surface.blit(back_text, (back_rect.centerx - back_text.get_width()//2, back_rect.centery - back_text.get_height()//2))
    
    def update_gameplay(self, keys, events):
        if self.current_level:
            self.current_level.update(keys, events)
            
            if self.current_level.completed:
                self.stats.add_score(self.current_level.level_score)
                level_key = str(self.selected_level)
                if self.current_level.level_score > self.stats.data["best_level_scores"].get(level_key, 0):
                    self.stats.data["best_level_scores"][level_key] = self.current_level.level_score
                self.stats.data["levels_completed"] += 1
                
                if self.current_level.hud.max_combo > self.stats.data.get("max_combo", 0):
                    self.stats.data["max_combo"] = self.current_level.hud.max_combo
                
                self.unlocked_levels = self.calculate_unlocked_levels()
                self.stats.save()
                self.state = "results"
            
            for event in events:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    if not self.current_level.dialogue.active and not self.current_level.quiz.active and not self.current_level.hud.show_cards:
                        self.state = "menu"
    
    def draw_gameplay(self):
        if self.current_level:
            self.current_level.draw(game_surface)
    
    # ==================== HARİTA MODU ====================
    def init_map_mode(self):
        """Harita modunu başlat"""
        # Başlangıç pozisyonu - Türkiye'nin ortası (Ankara civarı)
        start_x = int(SCREEN_WIDTH * 0.40)
        start_y = int(SCREEN_HEIGHT * 0.38)
        
        self.map_mode_data = {
            "robo_x": start_x,
            "robo_y": start_y,
            "robo_target_x": start_x,
            "robo_target_y": start_y,
            "robo_anim": 0,
            "robo_walking": False,
            "robo_direction": 1,  # 1: sağa, -1: sola
            "detective_anim": 0,
            "current_forest": None,
            "investigating": False,
            "investigate_progress": 0,
            "zoom_level": 1.0,
            "zoom_target": 1.0,
            "zoom_center_x": 0,
            "zoom_center_y": 0,
            "show_question": False,
            "question_answered": False,
            "correct_answer": False,
            "selected_answer": -1,
            "current_question": None,
            "show_go_button": False,
            "selected_level": 1,
            "anim_frame": 0,
            "fire_warning": None,
            "fire_warning_timer": 0,
            "particles": ParticleSystem()
        }
        # Rastgele bir ormanda yangın uyarısı başlat
        self._trigger_fire_warning()
    
    def _trigger_fire_warning(self):
        """Rastgele bir ormanda yangın uyarısı tetikle"""
        forests = list(IMPORTANT_FORESTS.keys())
        # Sadece level'ı olan ormanları seç
        valid_forests = [f for f in forests if IMPORTANT_FORESTS[f].get("level", 0) > 0]
        if valid_forests:
            forest_key = random.choice(valid_forests)
            forest = IMPORTANT_FORESTS[forest_key]
            self.map_mode_data["fire_warning"] = {
                "key": forest_key,
                "name": forest["name"],
                "pos": forest["pos"],
                "level": forest["level"],
                "region": forest.get("region", "akdeniz"),
                "fire_cause": forest.get("fire_cause", "Bilinmeyen sebep")
            }
            self.map_mode_data["fire_warning_timer"] = 180  # 3 saniye yanıp sönme
    
    def update_map_mode(self, events, mouse_pos, keys):
        """Harita modunu güncelle"""
        if not self.map_mode_data:
            return
        
        data = self.map_mode_data
        data["anim_frame"] += 0.05
        data["robo_anim"] += 0.1
        data["detective_anim"] += 0.08
        data["particles"].update()
        
        # Yaprak parçacıkları
        if random.random() < 0.02:
            data["particles"].add_particle(random.randint(0, SCREEN_WIDTH), -10, "leaf")
        
        # Yangın uyarısı timer
        if data["fire_warning_timer"] > 0:
            data["fire_warning_timer"] -= 1
        
        # Türkiye sınırları (denize girmemesi için)
        TURKEY_BOUNDS = {
            "min_x": int(SCREEN_WIDTH * 0.08),
            "max_x": int(SCREEN_WIDTH * 0.95),
            "min_y": int(SCREEN_HEIGHT * 0.15),
            "max_y": int(SCREEN_HEIGHT * 0.75)
        }
        
        # Robo hareket - sadece tıklama ile (WASD kaldırıldı)
        
        # Robo hareket animasyonu - yürüyerek gitsin
        dx = data["robo_target_x"] - data["robo_x"]
        dy = data["robo_target_y"] - data["robo_y"]
        distance = math.sqrt(dx*dx + dy*dy)
        
        if distance > 3:
            # Sabit hızda yürüme (piksel/frame)
            speed = 4.0
            data["robo_x"] += (dx / distance) * speed
            data["robo_y"] += (dy / distance) * speed
            data["robo_walking"] = True
            # Yürüme yönünü kaydet
            data["robo_direction"] = 1 if dx > 0 else -1
        else:
            data["robo_walking"] = False
        
        # Zoom animasyonu
        if abs(data["zoom_level"] - data["zoom_target"]) > 0.01:
            data["zoom_level"] += (data["zoom_target"] - data["zoom_level"]) * 0.05
        
        # İnceleme ilerleme
        if data["investigating"]:
            data["investigate_progress"] += 2
            if data["investigate_progress"] >= 100:
                data["investigating"] = False
                data["show_question"] = True
                # Orman bazlı soruyu yükle
                # Orman bazlı soruyu yükle - ALL_EDUCATIONAL_QUIZZES'dan
                forest_key = data["fire_warning"].get("key", "")
                forest_data = IMPORTANT_FORESTS.get(forest_key, {})
                quiz_category = forest_data.get("quiz_category", "A")
                
                # Kategoriden rastgele soru seç
                category_questions = ALL_EDUCATIONAL_QUIZZES.get(quiz_category, FIRE_KNOWLEDGE_QUIZ)
                if category_questions:
                    selected_quiz = random.choice(category_questions)
                    data["current_question"] = {
                        "text": selected_quiz["question"],
                        "options": selected_quiz["options"],
                        "correct": selected_quiz["correct"],
                        "explanation": selected_quiz["explanation"],
                        "category": quiz_category
                    }
                else:
                    # Varsayılan soru
                    data["current_question"] = {
                        "text": "Bu yangının sebebi ne olabilir?",
                        "options": ["Cam kırıkları güneş ışığını odakladı", "Piknik ateşi söndürülmeden bırakıldı", "Sigara izmariti ormana atıldı"],
                        "correct": 0,
                        "explanation": "Cam mercek etkisi yaparak yangın çıkarabilir!",
                        "category": "A"
                    }
        
        # Yangın bölgesine yaklaşma kontrolü
        if data["fire_warning"] and not data["investigating"] and not data["show_question"]:
            fw = data["fire_warning"]
            fx = fw["pos"][0] * SCREEN_WIDTH
            fy = fw["pos"][1] * SCREEN_HEIGHT
            dist = math.sqrt((data["robo_x"] - fx)**2 + (data["robo_y"] - fy)**2)
            
            if dist < 60:
                # Dedektif incelemeye başlasın
                data["investigating"] = True
                data["investigate_progress"] = 0
                data["zoom_target"] = 2.0
                data["zoom_center_x"] = fx
                data["zoom_center_y"] = fy
                data["current_forest"] = fw
        
        # Event işleme
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if data["show_question"]:
                        data["show_question"] = False
                        data["zoom_target"] = 1.0
                    else:
                        self.state = "menu"
                        self.map_mode_data = None
                
                # Soru cevaplama (1, 2, 3 tuşları)
                if data["show_question"] and not data["question_answered"]:
                    if event.key in [pygame.K_1, pygame.K_2, pygame.K_3]:
                        answer = event.key - pygame.K_1  # 0, 1, 2
                        data["selected_answer"] = answer
                        # Doğru cevap kontrolü
                        correct_idx = data["current_question"]["correct"]
                        data["correct_answer"] = (answer == correct_idx)
                        data["question_answered"] = True
                        data["show_go_button"] = True
            
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # Soru ekranında tıklama ile cevap verme
                if data["show_question"] and not data["question_answered"]:
                    question_data = data.get("current_question")
                    if question_data:
                        box_w = 700
                        box_h = 420
                        box_x = (SCREEN_WIDTH - box_w) // 2
                        box_y = (SCREEN_HEIGHT - box_h) // 2 - 30
                        
                        # Seçeneklere tıklama kontrolü
                        for i in range(len(question_data["options"])):
                            opt_y = box_y + 140 + i * 60
                            opt_rect = pygame.Rect(box_x + 30, opt_y, box_w - 60, 50)
                            if opt_rect.collidepoint(mouse_pos):
                                data["selected_answer"] = i
                                correct_idx = question_data["correct"]
                                data["correct_answer"] = (i == correct_idx)
                                data["question_answered"] = True
                                data["show_go_button"] = True
                                break
                
                # "Ormana Git" butonuna tıklama
                elif data["show_go_button"]:
                    btn_rect = pygame.Rect(SCREEN_WIDTH//2 - 150, SCREEN_HEIGHT - 120, 300, 60)
                    if btn_rect.collidepoint(mouse_pos):
                        # Oyuna geç
                        self.selected_level = data["current_forest"]["level"]
                        self.current_level = Level(self.selected_level, self.stats)
                        self.state = "gameplay"
                        self.map_mode_data = None
                
                # Haritada tıklama ile hareket
                elif not data["investigating"] and not data["show_question"]:
                    # Önce bir ormana tıklanıp tıklanmadığını kontrol et
                    clicked_forest = None
                    for forest_key, forest in IMPORTANT_FORESTS.items():
                        fx = int(forest["pos"][0] * SCREEN_WIDTH)
                        fy = int(forest["pos"][1] * SCREEN_HEIGHT)
                        dist = math.sqrt((mouse_pos[0] - fx)**2 + (mouse_pos[1] - fy)**2)
                        if dist < 30:  # Orman noktasına yakın tıklama
                            clicked_forest = (forest_key, forest, fx, fy)
                            break
                    
                    if clicked_forest:
                        # Ormana tıklandı - direkt oraya git
                        forest_key, forest, fx, fy = clicked_forest
                        data["robo_target_x"] = fx
                        data["robo_target_y"] = fy
                    else:
                        # Boş alana tıklandı - Türkiye sınırları içinde hareket
                        target_x = max(int(SCREEN_WIDTH * 0.08), min(int(SCREEN_WIDTH * 0.95), mouse_pos[0]))
                        target_y = max(int(SCREEN_HEIGHT * 0.15), min(int(SCREEN_HEIGHT * 0.75), mouse_pos[1]))
                        data["robo_target_x"] = target_x
                        data["robo_target_y"] = target_y
    
    def draw_map_mode(self):
        """Harita modunu çiz"""
        if not self.map_mode_data:
            return
        
        data = self.map_mode_data
        
        # Arka plan - Türkiye haritası
        self._draw_turkey_map(game_surface, data)
        
        # Parçacıklar
        data["particles"].draw(game_surface)
        
        # Yangın uyarısı
        if data["fire_warning"] and not data["investigating"]:
            self._draw_fire_warning(game_surface, data)
        
        # Robo Orman
        if not data["show_question"]:
            self._draw_robo_orman(game_surface, data)
        
        # Dedektif inceleme
        if data["investigating"]:
            self._draw_detective_investigating(game_surface, data)
        
        # Soru ekranı
        if data["show_question"]:
            self._draw_question_screen(game_surface, data)
        
        # HUD
        self._draw_map_hud(game_surface, data)
    
    def _draw_turkey_map(self, surface, data):
        """Türkiye fiziki haritasını çiz - Gerçek harita görseli ile"""
        # Harita görselini yükle (ilk seferde)
        if not hasattr(self, '_map_image') or self._map_image is None:
            try:
                import os
                map_path = os.path.join(os.path.dirname(__file__), "harita.jpg")
                self._map_image_original = pygame.image.load(map_path).convert()
                # Ekrana sığdır
                self._map_image = pygame.transform.scale(self._map_image_original, (SCREEN_WIDTH, SCREEN_HEIGHT))
            except Exception as e:
                print(f"Harita yüklenemedi: {e}")
                self._map_image = None
        
        # Zoom hesaplama
        zoom = data["zoom_level"]
        
        if self._map_image and zoom <= 1.0:
            # Normal görünüm - haritayı direkt çiz
            surface.blit(self._map_image, (0, 0))
        elif self._map_image and zoom > 1.0:
            # Yakınlaştırılmış görünüm
            cx = data["zoom_center_x"]
            cy = data["zoom_center_y"]
            
            # Yakınlaştırılmış boyut
            zoomed_w = int(SCREEN_WIDTH * zoom)
            zoomed_h = int(SCREEN_HEIGHT * zoom)
            
            # Haritayı büyüt
            zoomed_map = pygame.transform.scale(self._map_image_original, (zoomed_w, zoomed_h))
            
            # Merkez noktasını hesapla
            # cx, cy ekran koordinatları -> harita koordinatlarına çevir
            map_cx = int(cx * zoom)
            map_cy = int(cy * zoom)
            
            # Görünür alanın sol üst köşesi
            view_x = map_cx - SCREEN_WIDTH // 2
            view_y = map_cy - SCREEN_HEIGHT // 2
            
            # Sınırları kontrol et
            view_x = max(0, min(zoomed_w - SCREEN_WIDTH, view_x))
            view_y = max(0, min(zoomed_h - SCREEN_HEIGHT, view_y))
            
            # Görünür alanı kes ve çiz
            view_rect = pygame.Rect(view_x, view_y, SCREEN_WIDTH, SCREEN_HEIGHT)
            surface.blit(zoomed_map, (0, 0), view_rect)
        else:
            # Harita yüklenemezse yeşil zemin
            draw_gradient_rect(surface, (40, 80, 40), (60, 120, 60), pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        # Önemli ormanları işaretle (sadece normal görünümde)
        if zoom <= 1.2:
            for forest_key, forest in IMPORTANT_FORESTS.items():
                fx = int(forest["pos"][0] * SCREEN_WIDTH)
                fy = int(forest["pos"][1] * SCREEN_HEIGHT)
                
                # Orman noktası - yeşil parlayan daire
                glow = abs(math.sin(data["anim_frame"] + fx * 0.01)) * 20
                pygame.draw.circle(surface, (0, 100, 0), (fx, fy), int(14 + glow/2))
                pygame.draw.circle(surface, (50, 180, 50), (fx, fy), 10)
                pygame.draw.circle(surface, (100, 255, 100), (fx, fy), 6)
                
                # İsim etiketi
                name_text = font_tiny.render(forest["name"], True, WHITE)
                # Arka plan
                text_bg = pygame.Rect(fx - name_text.get_width()//2 - 3, fy + 16, name_text.get_width() + 6, 18)
                pygame.draw.rect(surface, (0, 50, 0, 180), text_bg, border_radius=4)
                surface.blit(name_text, (fx - name_text.get_width()//2, fy + 18))
    
    def _draw_fire_warning(self, surface, data):
        """Yangın uyarısını çiz"""
        fw = data["fire_warning"]
        fx = int(fw["pos"][0] * SCREEN_WIDTH)
        fy = int(fw["pos"][1] * SCREEN_HEIGHT)
        
        # Yanıp sönen uyarı
        flash = abs(math.sin(data["anim_frame"] * 4))
        
        # Kırmızı halka
        ring_size = 30 + int(flash * 15)
        pygame.draw.circle(surface, (255, int(50 + flash * 100), 0), (fx, fy), ring_size, 4)
        
        # Ateş ikonu
        fire_points = [
            (fx, fy - 20),
            (fx - 10, fy + 5),
            (fx - 5, fy),
            (fx, fy + 10),
            (fx + 5, fy),
            (fx + 10, fy + 5)
        ]
        pygame.draw.polygon(surface, (255, 100, 0), fire_points)
        pygame.draw.polygon(surface, (255, 200, 0), [(fx, fy - 15), (fx - 5, fy), (fx + 5, fy)])
        
        # Uyarı metni
        if data["fire_warning_timer"] > 0 or int(data["anim_frame"] * 2) % 2 == 0:
            warning_text = font_small.render(f"⚠ YANGIN: {fw['name']}", True, (255, 100, 100))
            text_x = SCREEN_WIDTH//2 - warning_text.get_width()//2
            pygame.draw.rect(surface, (50, 0, 0), (text_x - 10, 70, warning_text.get_width() + 20, 35), border_radius=8)
            surface.blit(warning_text, (text_x, 75))
    
    def _draw_robo_orman(self, surface, data):
        """Robo Orman karakterini çiz - yürüme animasyonlu"""
        x = int(data["robo_x"])
        y = int(data["robo_y"])
        walking = data.get("robo_walking", False)
        direction = data.get("robo_direction", 1)
        
        # Yürürken zıplama, dururken hafif sallanma
        if walking:
            # Yürüme zıplaması
            walk_bounce = abs(math.sin(data["robo_anim"] * 8)) * 5
            hover = walk_bounce
            # Tekerlek dönüşü
            wheel_rot = data["robo_anim"] * 10
        else:
            hover = math.sin(data["robo_anim"]) * 3
            wheel_rot = 0
        
        # Gölge (yürürken daha küçük - zıplıyor)
        shadow_size = 35 if not walking else 30
        pygame.draw.ellipse(surface, (0, 0, 0, 80), (x - shadow_size//2, y + 45, shadow_size, 12))
        
        # Tekerlekler - yürürken döner
        wheel_y = int(y + 40 + hover)
        pygame.draw.circle(surface, (60, 60, 70), (x - 12, wheel_y), 8)
        pygame.draw.circle(surface, (60, 60, 70), (x + 12, wheel_y), 8)
        # Tekerlek çizgileri (dönüş efekti)
        if walking:
            for i in range(4):
                angle = wheel_rot + i * 1.57
                lx = int(math.cos(angle) * 5)
                ly = int(math.sin(angle) * 5)
                pygame.draw.line(surface, (40, 40, 50), (x - 12 - lx, wheel_y - ly), (x - 12 + lx, wheel_y + ly), 2)
                pygame.draw.line(surface, (40, 40, 50), (x + 12 - lx, wheel_y - ly), (x + 12 + lx, wheel_y + ly), 2)
        
        # Gövde
        pygame.draw.rect(surface, (50, 130, 60), (x - 18, int(y + 5 + hover), 36, 30), border_radius=8)
        
        # LED'ler - yürürken daha hızlı yanıp söner
        led_speed = 4 if walking else 2
        for i in range(3):
            led_on = (data["robo_anim"] * led_speed + i) % 3 < 1.5
            led_color = (0, 255, 100) if led_on else (0, 80, 40)
            pygame.draw.circle(surface, led_color, (x - 8 + i * 8, int(y + 28 + hover)), 3)
        
        # Kafa - yürürken yöne doğru hafif eğilir
        head_tilt = direction * 2 if walking else 0
        pygame.draw.rect(surface, (70, 70, 80), (x - 14 + head_tilt, int(y - 15 + hover), 28, 22), border_radius=6)
        
        # Gözler - yürürken yöne bakar
        eye_glow = int(180 + abs(math.sin(data["robo_anim"] * 2)) * 75)
        eye_offset = direction * 2 if walking else 0
        pygame.draw.circle(surface, (0, eye_glow, 80), (x - 5 + eye_offset + head_tilt, int(y - 5 + hover)), 4)
        pygame.draw.circle(surface, (0, eye_glow, 80), (x + 5 + eye_offset + head_tilt, int(y - 5 + hover)), 4)
        
        # Anten - yürürken daha çok sallanır
        ant_speed = 3 if walking else 1.5
        ant_sway = math.sin(data["robo_anim"] * ant_speed) * (6 if walking else 3)
        pygame.draw.line(surface, (100, 100, 110), (x + head_tilt, int(y - 15 + hover)), (int(x + ant_sway + head_tilt), int(y - 30 + hover)), 2)
        ant_color = (0, 255, 100) if math.sin(data["robo_anim"] * 4) > 0 else (0, 150, 60)
        pygame.draw.circle(surface, ant_color, (int(x + ant_sway + head_tilt), int(y - 30 + hover)), 4)
        
        # İsim
        name_text = font_tiny.render("ROBO ORMAN", True, (100, 255, 100))
        surface.blit(name_text, (x - name_text.get_width()//2, int(y - 50 + hover)))
    
    def _draw_detective_investigating(self, surface, data):
        """Dedektif inceleme animasyonunu çiz - Profesyonel yakınlaştırma"""
        progress = data["investigate_progress"]
        forest = data["current_forest"]
        
        if not forest:
            return
        
        # Zoom seviyesini progress'e göre ayarla
        data["zoom_level"] = 1.0 + (progress / 100) * 1.5  # 1.0'dan 2.5'e
        data["zoom_center_x"] = forest["pos"][0] * SCREEN_WIDTH
        data["zoom_center_y"] = forest["pos"][1] * SCREEN_HEIGHT
        
        # Ekran merkezinde büyüteç çerçevesi
        cx = SCREEN_WIDTH // 2
        cy = SCREEN_HEIGHT // 2
        
        # Büyüteç boyutu (progress'e göre büyür)
        mag_radius = 80 + int(progress * 1.2)
        
        # Dış karartma (büyüteç dışı)
        if progress > 20:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, int(120 * min(1.0, progress / 50))))
            # Büyüteç alanını şeffaf yap
            pygame.draw.circle(overlay, (0, 0, 0, 0), (cx, cy), mag_radius + 10)
            surface.blit(overlay, (0, 0))
        
        # Büyüteç çerçevesi - altın rengi profesyonel görünüm
        if progress > 10:
            # Dış halka (gölge)
            pygame.draw.circle(surface, (80, 60, 20), (cx + 3, cy + 3), mag_radius + 8, 12)
            # Ana çerçeve
            pygame.draw.circle(surface, (180, 150, 80), (cx, cy), mag_radius + 6, 10)
            pygame.draw.circle(surface, (220, 190, 100), (cx, cy), mag_radius + 2, 4)
            pygame.draw.circle(surface, (255, 240, 180), (cx, cy), mag_radius - 2, 2)
            
            # Cam parlaması
            glare_offset = int(mag_radius * 0.3)
            pygame.draw.arc(surface, (255, 255, 255, 100), 
                          (cx - mag_radius + 20, cy - mag_radius + 20, mag_radius, mag_radius),
                          0.3, 1.8, 4)
            
            # Büyüteç sapı
            handle_angle = 0.785  # 45 derece
            hx1 = cx + int((mag_radius + 5) * math.cos(handle_angle))
            hy1 = cy + int((mag_radius + 5) * math.sin(handle_angle))
            hx2 = hx1 + 80
            hy2 = hy1 + 80
            
            # Sap gölgesi
            pygame.draw.line(surface, (60, 40, 10), (hx1 + 3, hy1 + 3), (hx2 + 3, hy2 + 3), 18)
            # Ana sap
            pygame.draw.line(surface, (140, 100, 40), (hx1, hy1), (hx2, hy2), 14)
            pygame.draw.line(surface, (180, 140, 60), (hx1, hy1), (hx2, hy2), 10)
            pygame.draw.line(surface, (200, 170, 90), (hx1 + 2, hy1 - 2), (hx2 + 2, hy2 - 2), 3)
        
        # Yangın efekti (büyüteç içinde)
        if progress > 40:
            fire_intensity = (progress - 40) / 60  # 0'dan 1'e
            for i in range(int(5 * fire_intensity) + 1):
                fire_x = cx + random.randint(-int(mag_radius * 0.6), int(mag_radius * 0.6))
                fire_y = cy + random.randint(-int(mag_radius * 0.4), int(mag_radius * 0.4))
                fire_size = random.randint(8, 20)
                # Ateş renkleri
                fire_colors = [(255, 50, 0), (255, 100, 0), (255, 150, 0), (255, 200, 50)]
                pygame.draw.circle(surface, random.choice(fire_colors), (fire_x, fire_y), fire_size)
        
        # Dedektif robotu (sağ alt köşede)
        self._draw_detective_character(surface, data, SCREEN_WIDTH - 100, SCREEN_HEIGHT - 180)
        
        # İlerleme çubuğu
        bar_w = 300
        bar_h = 20
        bar_x = SCREEN_WIDTH//2 - bar_w//2
        bar_y = SCREEN_HEIGHT - 80
        pygame.draw.rect(surface, (40, 40, 40), (bar_x, bar_y, bar_w, 20), border_radius=10)
        pygame.draw.rect(surface, (100, 200, 100), (bar_x, bar_y, int(bar_w * progress / 100), 20), border_radius=10)
        
        # Metin
        text = font_small.render("Dedektif inceliyor...", True, WHITE)
        surface.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, bar_y - 35))
    
    def _draw_detective_character(self, surface, data, x, y):
        """Dedektif robot karakterini çiz"""
        hover = math.sin(data["detective_anim"] * 0.8) * 2
        
        # Gölge
        pygame.draw.ellipse(surface, (0, 0, 0, 60), (x - 25, y + 65, 50, 15))
        
        # Tekerlekler
        pygame.draw.circle(surface, (50, 50, 60), (x - 15, int(y + 55 + hover)), 10)
        pygame.draw.circle(surface, (70, 70, 80), (x - 15, int(y + 55 + hover)), 6)
        pygame.draw.circle(surface, (50, 50, 60), (x + 15, int(y + 55 + hover)), 10)
        pygame.draw.circle(surface, (70, 70, 80), (x + 15, int(y + 55 + hover)), 6)
        
        # Gövde - kahverengi palto
        pygame.draw.rect(surface, (60, 45, 30), (x - 22, int(y + 15 + hover), 44, 40), border_radius=8)
        pygame.draw.rect(surface, (90, 70, 45), (x - 19, int(y + 18 + hover), 38, 34), border_radius=6)
        
        # Düğmeler
        for i in range(3):
            pygame.draw.circle(surface, (200, 180, 120), (x, int(y + 25 + i * 10 + hover)), 3)
        
        # Kafa
        pygame.draw.rect(surface, (60, 60, 70), (x - 16, int(y - 8 + hover), 32, 26), border_radius=8)
        pygame.draw.rect(surface, (80, 80, 90), (x - 14, int(y - 6 + hover), 28, 22), border_radius=6)
        
        # Dedektif şapka
        pygame.draw.ellipse(surface, (50, 40, 30), (x - 20, int(y - 12 + hover), 40, 14))
        pygame.draw.rect(surface, (50, 40, 30), (x - 14, int(y - 22 + hover), 28, 14), border_radius=5)
        pygame.draw.rect(surface, (100, 80, 50), (x - 14, int(y - 10 + hover), 28, 4))
        
        # Sol göz - normal
        pygame.draw.circle(surface, (0, 200, 255), (x - 6, int(y + 4 + hover)), 5)
        pygame.draw.circle(surface, (150, 230, 255), (x - 6, int(y + 3 + hover)), 2)
        
        # Sağ göz - büyüteç
        mag_bob = math.sin(data["detective_anim"] * 2) * 2
        pygame.draw.circle(surface, (180, 150, 80), (x + 8 + int(mag_bob), int(y + 4 + hover)), 10, 3)
        pygame.draw.circle(surface, (200, 220, 255), (x + 8 + int(mag_bob), int(y + 4 + hover)), 7)
        pygame.draw.line(surface, (150, 120, 60), 
                        (x + 15 + int(mag_bob), int(y + 11 + hover)),
                        (x + 25 + int(mag_bob), int(y + 21 + hover)), 4)
        
        # Anten - sarı ışık
        ant_sway = math.sin(data["detective_anim"] * 1.2) * 3
        pygame.draw.line(surface, (100, 100, 110), (x, int(y - 22 + hover)), (int(x + ant_sway), int(y - 35 + hover)), 2)
        pygame.draw.circle(surface, (255, 200, 50), (int(x + ant_sway), int(y - 35 + hover)), 5)
        
        # İsim
        name_text = font_tiny.render("CLUE-BOT", True, (255, 200, 100))
        surface.blit(name_text, (x - name_text.get_width()//2, int(y - 55 + hover)))
    
    def _draw_question_screen(self, surface, data):
        """Soru ekranını çiz"""
        forest = data["current_forest"]
        if not forest:
            return
        
        # Orman bazlı soru al
        question_data = data.get("current_question")
        if not question_data:
            # Varsayılan soru
            question_data = {
                "text": "Bu yangının sebebi ne olabilir?",
                "options": ["Cam kırıkları güneş ışığını odakladı", "Piknik ateşi söndürülmeden bırakıldı", "Sigara izmariti ormana atıldı"],
                "correct": 0,
                "explanation": "Cam mercek etkisi yaparak yangın çıkarabilir!"
            }
        
        # Karartma
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        surface.blit(overlay, (0, 0))
        
        # Soru kutusu
        box_w = 700
        box_h = 420
        box_x = (SCREEN_WIDTH - box_w) // 2
        box_y = (SCREEN_HEIGHT - box_h) // 2 - 30
        
        pygame.draw.rect(surface, (30, 50, 30), (box_x, box_y, box_w, box_h), border_radius=20)
        pygame.draw.rect(surface, (100, 180, 100), (box_x, box_y, box_w, box_h), 4, border_radius=20)
        
        # Başlık
        fire_cause = forest.get("fire_cause", "Bilinmeyen sebep")
        title = font_medium.render(f"🔥 {forest['name']} Yangını", True, (255, 200, 100))
        surface.blit(title, (box_x + box_w//2 - title.get_width()//2, box_y + 15))
        
        # Yangın sebebi bilgisi
        cause_text = font_tiny.render(f"Sebep: {fire_cause}", True, (255, 150, 100))
        surface.blit(cause_text, (box_x + box_w//2 - cause_text.get_width()//2, box_y + 48))
        
        # Kategori bilgisi
        category = question_data.get("category", "A")
        category_names = {
            "A": "Bölüm A: Yangın Bilgi Düzeyi",
            "B": "Bölüm B: Davranış ve Farkındalık", 
            "C": "Bölüm C: Orman Türleri ve İsimleri",
            "D": "Bölüm D: Ekosistem ve Ormanın Önemi"
        }
        cat_text = font_tiny.render(category_names.get(category, "Değerlendirme Sorusu"), True, (150, 200, 150))
        surface.blit(cat_text, (box_x + box_w//2 - cat_text.get_width()//2, box_y + 68))
        
        # Soru
        question = font_small.render(question_data["text"], True, WHITE)
        surface.blit(question, (box_x + 30, box_y + 90))
        
        # Seçenekler
        options = question_data["options"]
        correct_idx = question_data["correct"]
        selected = data.get("selected_answer", -1)
        
        for i, opt in enumerate(options):
            opt_y = box_y + 140 + i * 60
            opt_rect = pygame.Rect(box_x + 30, opt_y, box_w - 60, 50)
            
            if data["question_answered"]:
                if i == correct_idx:
                    color = (50, 150, 50)  # Doğru cevap - yeşil
                    border_color = (100, 255, 100)
                elif i == selected and i != correct_idx:
                    color = (150, 50, 50)  # Yanlış seçim - kırmızı
                    border_color = (255, 100, 100)
                else:
                    color = (50, 50, 50)
                    border_color = (100, 100, 100)
            else:
                color = (50, 70, 50)
                border_color = (100, 150, 100)
            
            pygame.draw.rect(surface, color, opt_rect, border_radius=10)
            pygame.draw.rect(surface, border_color, opt_rect, 2, border_radius=10)
            
            opt_text = font_small.render(f"{i+1}. {opt}", True, WHITE)
            surface.blit(opt_text, (opt_rect.x + 15, opt_rect.centery - opt_text.get_height()//2))
        
        # Cevaplandıysa açıklama
        if data["question_answered"]:
            if data.get("correct_answer", False):
                result_text = font_small.render("✓ DOĞRU!", True, (100, 255, 100))
            else:
                result_text = font_small.render("✗ YANLIŞ!", True, (255, 100, 100))
            surface.blit(result_text, (box_x + box_w//2 - result_text.get_width()//2, box_y + box_h - 90))
            
            exp_text = font_tiny.render(question_data["explanation"], True, (200, 255, 200))
            surface.blit(exp_text, (box_x + box_w//2 - exp_text.get_width()//2, box_y + box_h - 60))
        
        # Ormana Git butonu
        if data["show_go_button"]:
            btn_rect = pygame.Rect(SCREEN_WIDTH//2 - 150, SCREEN_HEIGHT - 120, 300, 60)
            pygame.draw.rect(surface, (0, 150, 50), btn_rect, border_radius=15)
            pygame.draw.rect(surface, (100, 255, 100), btn_rect, 3, border_radius=15)
            
            btn_text = font_medium.render("🌲 Yangını Söndür!", True, WHITE)
            surface.blit(btn_text, (btn_rect.centerx - btn_text.get_width()//2, btn_rect.centery - btn_text.get_height()//2))
    
    def _draw_map_hud(self, surface, data):
        """Harita modu HUD"""
        # Üst bar
        pygame.draw.rect(surface, (20, 40, 20, 200), (0, 0, SCREEN_WIDTH, 55))
        pygame.draw.line(surface, (100, 180, 100), (0, 55), (SCREEN_WIDTH, 55), 2)
        
        # Başlık
        title = font_medium.render("🗺️ Türkiye Orman Haritası", True, WHITE)
        surface.blit(title, (20, 10))
        
        # Kontroller - sadece tıklama
        controls = font_tiny.render("Tıkla: Hareket Et | Ormana Tıkla: Oraya Git | ESC: Menü", True, (150, 150, 150))
        surface.blit(controls, (SCREEN_WIDTH - controls.get_width() - 20, 20))
        
        # Yangın uyarısı varsa bilgi göster
        if data["fire_warning"] and not data["investigating"] and not data["show_question"]:
            fw = data["fire_warning"]
            info_text = font_small.render(f"⚠️ {fw['name']}'da yangın! Oraya git!", True, (255, 200, 100))
            info_bg = pygame.Rect(SCREEN_WIDTH//2 - info_text.get_width()//2 - 10, 60, info_text.get_width() + 20, 30)
            pygame.draw.rect(surface, (80, 40, 0), info_bg, border_radius=8)
            surface.blit(info_text, (info_bg.x + 10, info_bg.y + 5))

    def update_results(self, events, mouse_pos):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key in [pygame.K_SPACE, pygame.K_RETURN, pygame.K_ESCAPE]:
                    # Harita moduna geri dön ve yeni yangın uyarısı tetikle
                    self.state = "map_mode"
                    self.init_map_mode()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                btn_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT - 90, 300, 55)
                if btn_rect.collidepoint(mouse_pos):
                    # Harita moduna geri dön ve yeni yangın uyarısı tetikle
                    self.state = "map_mode"
                    self.init_map_mode()
    
    def draw_results(self):
        draw_gradient_rect(game_surface, (20, 60, 20), (40, 100, 40), pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        # Baslik
        title = font_large.render("SEVIYE TAMAMLANDI!", True, YELLOW)
        game_surface.blit(title, (SCREEN_WIDTH // 2 - title.get_width()//2, 40))
        
        if self.current_level:
            level_name = font_medium.render(self.current_level.level_data["name"], True, WHITE)
            game_surface.blit(level_name, (SCREEN_WIDTH // 2 - level_name.get_width()//2, 110))
            
            # Sonuclar paneli
            panel = pygame.Rect(SCREEN_WIDTH // 2 - 350, 160, 700, 420)
            pygame.draw.rect(game_surface, CREAM, panel, border_radius=20)
            pygame.draw.rect(game_surface, DARK_GREEN, panel, 5, border_radius=20)
            
            results = [
                ("Toplam Puan", str(self.current_level.level_score), YELLOW),
                ("Kurtarilan Hayvanlar", f"{self.current_level.hud.animals_rescued}/{len(self.current_level.animals)}", GREEN),
                ("Sondurulen Yanginlar", f"{self.current_level.hud.fires_extinguished}/{len(self.current_level.fires)}", ORANGE),
                ("Toplanan Atiklar", f"{self.current_level.hud.items_collected}/{len(self.current_level.collectibles)}", BLUE),
                ("Dogru Cevaplar", str(self.current_level.hud.correct_answers), GREEN),
                ("Yanlis Cevaplar", str(self.current_level.hud.wrong_answers), RED),
                ("En Yuksek Combo", f"x{self.current_level.hud.max_combo}", ORANGE),
                ("Kazanilan Kartlar", str(len(self.current_level.hud.knowledge_cards)), LIGHT_BLUE)
            ]
            
            for i, (label, value, color) in enumerate(results):
                col = i % 2
                row = i // 2
                x = panel.x + 30 + col * 340
                y = panel.y + 25 + row * 70
                
                result_rect = pygame.Rect(x, y, 310, 55)
                pygame.draw.rect(game_surface, WHITE, result_rect, border_radius=12)
                pygame.draw.rect(game_surface, color, result_rect, 3, border_radius=12)
                
                label_text = font_small.render(label, True, DARK_GRAY)
                game_surface.blit(label_text, (result_rect.x + 15, result_rect.y + 8))
                
                value_text = font_medium.render(value, True, color)
                game_surface.blit(value_text, (result_rect.right - value_text.get_width() - 15, result_rect.y + 12))
            
            # Rutbe
            rank = self.stats.get_rank()
            rank_bg = pygame.Rect(panel.centerx - 180, panel.bottom - 80, 360, 55)
            pygame.draw.rect(game_surface, rank["color"], rank_bg, border_radius=27)
            rank_text = font_medium.render(f"RUTBE: {rank['title']}", True, WHITE)
            game_surface.blit(rank_text, (rank_bg.centerx - rank_text.get_width()//2, rank_bg.centery - rank_text.get_height()//2))
        
        # Devam butonu - Haritaya dön
        btn_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT - 90, 300, 55)
        is_hovered = btn_rect.collidepoint(get_scaled_mouse_pos())
        pygame.draw.rect(game_surface, (0, 140, 0) if is_hovered else (0, 100, 0), btn_rect, border_radius=27)
        pygame.draw.rect(game_surface, WHITE, btn_rect, 3, border_radius=27)
        btn_text = font_medium.render("🗺️ HARITAYA DON", True, WHITE)
        game_surface.blit(btn_text, (btn_rect.centerx - btn_text.get_width()//2, btn_rect.centery - btn_text.get_height()//2))


# ==================== SPLASH SCREEN ====================
def show_splash_screen():
    """Profesyonel giriş ekranı"""
    clock = pygame.time.Clock()
    start_time = pygame.time.get_ticks()
    duration = 3500  # 3.5 saniye
    
    # Arka plan
    splash_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    while True:
        elapsed = pygame.time.get_ticks() - start_time
        progress = min(elapsed / duration, 1.0)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                if elapsed > 500:  # İlk 0.5 saniye skip edilemez
                    return
        
        # Arka plan - koyu yeşil gradient
        for y in range(SCREEN_HEIGHT):
            ratio = y / SCREEN_HEIGHT
            r = int(10 + ratio * 20)
            g = int(40 + ratio * 30)
            b = int(20 + ratio * 15)
            pygame.draw.line(splash_surface, (r, g, b), (0, y), (SCREEN_WIDTH, y))
        
        # Animasyon fazları
        fade_in = min(elapsed / 800, 1.0)  # 0.8 saniye fade in
        
        # Logo/Başlık - fade in
        if fade_in > 0:
            alpha = int(255 * fade_in)
            
            # Ağaç ikonu (basit)
            tree_y = int(180 - (1 - fade_in) * 50)
            # Gövde
            pygame.draw.rect(splash_surface, (101, 67, 33), (SCREEN_WIDTH//2 - 15, tree_y + 80, 30, 60), border_radius=5)
            # Yapraklar
            for i, (size, offset) in enumerate([(90, 0), (70, -30), (50, -55)]):
                color = (34 + i*15, 120 + i*20, 34 + i*10)
                pygame.draw.polygon(splash_surface, color, [
                    (SCREEN_WIDTH//2, tree_y + offset),
                    (SCREEN_WIDTH//2 - size//2, tree_y + offset + size//2 + 20),
                    (SCREEN_WIDTH//2 + size//2, tree_y + offset + size//2 + 20)
                ])
            
            # Başlık
            title_font = pygame.font.Font(None, 72)
            title_text = title_font.render("ORMAN KORUYUCULARI", True, (200, 255, 200))
            title_rect = title_text.get_rect(center=(SCREEN_WIDTH//2, 340))
            splash_surface.blit(title_text, title_rect)
            
            # Alt başlık
            if elapsed > 600:
                sub_alpha = min((elapsed - 600) / 500, 1.0)
                subtitle_font = pygame.font.Font(None, 36)
                subtitle = subtitle_font.render("Genç Orman Gönüllüleri", True, (150, 200, 150))
                subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH//2, 390))
                splash_surface.blit(subtitle, subtitle_rect)
        
        # Yükleniyor barı
        if elapsed > 1000:
            bar_progress = min((elapsed - 1000) / 2000, 1.0)
            bar_width = 400
            bar_height = 8
            bar_x = SCREEN_WIDTH//2 - bar_width//2
            bar_y = 450
            
            # Bar arka plan
            pygame.draw.rect(splash_surface, (30, 60, 30), (bar_x, bar_y, bar_width, bar_height), border_radius=4)
            # Bar dolgu
            fill_width = int(bar_width * bar_progress)
            if fill_width > 0:
                pygame.draw.rect(splash_surface, (100, 200, 100), (bar_x, bar_y, fill_width, bar_height), border_radius=4)
            
            # Yükleniyor yazısı
            load_texts = ["Ormanlar yükleniyor...", "Ağaçlar dikiliyor...", "Hayvanlar uyanıyor...", "Hazır!"]
            text_idx = min(int(bar_progress * 4), 3)
            load_font = pygame.font.Font(None, 28)
            load_text = load_font.render(load_texts[text_idx], True, (120, 180, 120))
            load_rect = load_text.get_rect(center=(SCREEN_WIDTH//2, 480))
            splash_surface.blit(load_text, load_rect)
        
        # Yapımcı bilgisi
        if elapsed > 1500:
            info_alpha = min((elapsed - 1500) / 500, 1.0)
            info_font = pygame.font.Font(None, 24)
            info_text = info_font.render("Türkiye Ormanlarını Koruma Bilinci Projesi", True, (100, 140, 100))
            info_rect = info_text.get_rect(center=(SCREEN_WIDTH//2, 550))
            splash_surface.blit(info_text, info_rect)
            
            year_text = info_font.render("2024", True, (80, 120, 80))
            year_rect = year_text.get_rect(center=(SCREEN_WIDTH//2, 580))
            splash_surface.blit(year_text, year_rect)
        
        # Devam etmek için
        if elapsed > 2500:
            skip_font = pygame.font.Font(None, 22)
            blink = (elapsed // 400) % 2 == 0
            if blink:
                skip_text = skip_font.render("Devam etmek için herhangi bir tuşa basın...", True, (80, 120, 80))
                skip_rect = skip_text.get_rect(center=(SCREEN_WIDTH//2, 650))
                splash_surface.blit(skip_text, skip_rect)
        
        # Ekrana çiz
        screen.blit(splash_surface, (0, 0))
        pygame.display.flip()
        clock.tick(60)
        
        # Süre doldu
        if elapsed >= duration:
            return


# ==================== ANA PROGRAM ====================
if __name__ == "__main__":
    show_splash_screen()
    game = Game()
    game.run()
