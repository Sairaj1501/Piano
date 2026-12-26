import pygame
import sys
import os
import random
import math

# Initialize pygame
pygame.init()
pygame.mixer.init()

# Window settings
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 800
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("✨ Piano Experience ✨")

# Luxurious Color Palette
PEARL_WHITE = (252, 252, 255)
IVORY_WHITE = (255, 255, 245)
PURE_WHITE = (255, 255, 255)
EBONY_BLACK = (15, 15, 20)
PIANO_BLACK = (25, 25, 30)
RICH_WOOD = (139, 90, 43)
DARK_MAHOGANY = (85, 55, 28)
POLISHED_WOOD = (160, 100, 50)
LUXURY_GOLD = (212, 175, 55)
BRIGHT_GOLD = (255, 223, 0)
ROSE_GOLD = (183, 110, 121)
DIAMOND_GLOW = (200, 230, 255)
KEY_GLOW = (100, 255, 218)
BLACK_GLOW = (138, 43, 226)
BG_DEEP = (8, 8, 18)
BG_MID = (18, 15, 35)
BG_LIGHT = (35, 28, 55)
PANEL_LUXURY = (20, 18, 30)
TEXT_PLATINUM = (245, 245, 250)
TEXT_SILVER = (192, 192, 200)
AMBIENT_LIGHT = (255, 250, 240)

# Premium Font Setup
try:
    title_font = pygame.font.SysFont('Georgia', 72, bold=True)
    subtitle_font = pygame.font.SysFont('Georgia', 30)
    key_font = pygame.font.SysFont('Arial', 36, bold=True)
    note_font = pygame.font.SysFont('Arial', 26)
    info_font = pygame.font.SysFont('Segoe UI', 24)
    volume_font = pygame.font.SysFont('Arial', 20)
except:
    title_font = pygame.font.Font(None, 72)
    subtitle_font = pygame.font.Font(None, 30)
    key_font = pygame.font.Font(None, 36)
    note_font = pygame.font.Font(None, 26)
    info_font = pygame.font.Font(None, 24)
    volume_font = pygame.font.Font(None, 20)

# WHITE KEYS - Systematic musical scale: C4, D4, E4, F4, G4, A4, B4, C5
white_keys = [
    {"key": pygame.K_a, "note": "C4", "file": "Piano Notes/C.wav", "label": "A", "pos": 0},
    {"key": pygame.K_s, "note": "D4", "file": "Piano Notes/D.wav", "label": "S", "pos": 1},
    {"key": pygame.K_d, "note": "E4", "file": "Piano Notes/E.wav", "label": "D", "pos": 2},
    {"key": pygame.K_f, "note": "F4", "file": "Piano Notes/F.wav", "label": "F", "pos": 3},
    {"key": pygame.K_g, "note": "G4", "file": "Piano Notes/G.mp3", "label": "G", "pos": 4},
    {"key": pygame.K_h, "note": "A4", "file": "Piano Notes/A4.wav", "label": "H", "pos": 5},
    {"key": pygame.K_j, "note": "B4", "file": "Piano Notes/B.wav", "label": "J", "pos": 6},
    {"key": pygame.K_k, "note": "C5", "file": "Piano Notes/CC.wav", "label": "K", "pos": 7},
]

# BLACK KEYS - Positioned between white keys (sharps/flats)
black_keys = [
    {"key": pygame.K_w, "note": "C#4", "file": None, "label": "W", "after_pos": 0},
    {"key": pygame.K_e, "note": "D#4", "file": None, "label": "E", "after_pos": 1},
    {"key": pygame.K_t, "note": "F#4", "file": None, "label": "T", "after_pos": 3},
    {"key": pygame.K_y, "note": "G#4", "file": None, "label": "Y", "after_pos": 4},
    {"key": pygame.K_u, "note": "A#4", "file": None, "label": "U", "after_pos": 5},
]

# Load sounds with error handling
sounds = {}
for key_data in white_keys:
    try:
        if os.path.exists(key_data["file"]):
            sounds[key_data["key"]] = pygame.mixer.Sound(key_data["file"])
        else:
            print(f"Warning: {key_data['file']} not found!")
            sounds[key_data["key"]] = None
    except Exception as e:
        print(f"Error loading {key_data['file']}: {e}")
        sounds[key_data["key"]] = None

# Track pressed keys with animations
pressed_keys = {}
key_press_time = {}
key_press_intensity = {}
last_played_note = None
particles = []
volume = 0.7  # Volume control (0.0 to 1.0)

# Particle class for luxury effects
class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.vx = random.uniform(-2, 2)
        self.vy = random.uniform(-4, -1)
        self.life = 1.0
        self.size = random.randint(3, 8)
        self.color = color
        
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.1  # Gravity
        self.life -= 0.015
        self.size = max(1, self.size * 0.98)
        
    def draw(self, surface):
        if self.life > 0:
            alpha = int(self.life * 255)
            color_with_alpha = (*self.color, alpha)
            # Create a surface with per-pixel alpha
            particle_surf = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            pygame.draw.circle(particle_surf, color_with_alpha, (self.size, self.size), self.size)
            surface.blit(particle_surf, (int(self.x - self.size), int(self.y - self.size)), special_flags=pygame.BLEND_ALPHA_SDL2)
            return True
        return False

def draw_luxury_background(surface, time_offset):
    """Draw an animated luxury gradient background with ambient effects"""
    for y in range(WINDOW_HEIGHT):
        ratio = y / WINDOW_HEIGHT
        # Smooth gradient with multiple color transitions
        r = int(BG_DEEP[0] + (BG_LIGHT[0] - BG_DEEP[0]) * ratio)
        g = int(BG_DEEP[1] + (BG_LIGHT[1] - BG_DEEP[1]) * ratio)
        b = int(BG_DEEP[2] + (BG_LIGHT[2] - BG_DEEP[2]) * ratio)
        
        #luxury_frame(surface, x, y, width, height):
    """Draw premium polished wood piano frame with gold accents"""
    # Outer mahogany frame
    pygame.draw.rect(surface, DARK_MAHOGANY, (x - 30, y - 30, width + 60, height + 60), border_radius=20)
    
    # Polished wood middle layer
    pygame.draw.rect(surface, RICH_WOOD, (x - 25, y - 25, width + 50, height +, intensity=0):
    """Draw a luxurious white piano key with glow effects and smooth animations"""
    # Animated press depth
    press_offset = int(intensity * 8)
    y += press_offset
    
    # Soft shadow with blur effect
    for i in range(5, 0, -1):
        shadow_alpha = 30 - (i * 5)
        shadow_surf = pygame.Surface((width + i * 2, height + i * 2), pygame.SRCALPHA)
        shadow_rect = pygame.Rect(i, i, width, height)
        pygame.draw.rect(shadow_surf, (0, 0, 0, shadow_alpha), shadow_rect, border_radius=8)
        surface.blit(shadow_surf, (x - i, y - i), special_flags=pygame.BLEND_ALPHA_SDL2)
    
    # Glow effect when pressed
    if is_pressed:
        glow_size = int(40 * intensity)
        for radius in range(glow_size, 0, -5):
            glow_alpha = int((radius / glow_size) * 80)
            glow_color = (*KEY_GLOW, glow_alpha)
            glow_surf = pygame.Surface((width + radius * 2, height + radius * 2), pygame.SRCALPHA)
            glow_rect = pygame.Rect(radius, radius, width, height)
            pygame.draw.rect(glow_surf, glow_color, glow_rect, border_radius=8 + radius // 5)
            surface.blit(glow_surf, (x - radius, y - radius), special_flags=pygame.BLEND_ALPHA_SDL2)
    
    # Key body with gradient
    key_color = KEY_GLOW if is_pressed else PEARL_WHITE
    key_rect = pygame.Rect(x, y, width, height)
    pygame.draw.rect(surface, key_color, key_rect, border_radius=8)
    
    # Glossy highlight on top
    if not is_pressed:
        for i in range(25):
            alpha = int((25 - i) * 5)
            highlight_color = (255, 255, 255, alpha)
            highlight_surf = pygame.Surface((width - 10, 1), pygame.SRCALPHA), intensity=0):
    """Draw a luxurious black piano key with purple glow"""
    # Animated press depth
    press_offset = int(intensity * 5)
    y += press_offset
    
    # Purple glow when pressed
    if is_pressed:
        glow_size = int(30 * intensity)
        for radius in range(glow_size, 0, -4):
            glow_alpha = int((radius / glow_size) * 100)
            glow_color = (*BLACK_GLOW, glow_alpha)
            glow_surf = pygame.Surface((width + radius * 2, height + radius * 2), pygame.SRCALPHA)
            glow_rect = pygame.Rect(radius, radius, width, height)
            pygame.draw.rect(glow_surf, glow_color, glow_rect, border_radius=6 + radius // 4)
            surface.blit(glow_surf, (x - radius, y - radius), special_flags=pygame.BLEND_ALPHA_SDL2)
    
    # Key body
    key_color = BLACK_GLOW if is_pressed else PIANO_BLACK
    key_rect = pygame.Rect(x, y, width, height)
    pygame.draw.rect(surface, key_color, key_rect, border_radius=6)
    
    # Glossy highlight
    if not is_pressed:
        for i in range(12):
         luxury_header(surface, time_offset):
    """Draw luxurious animated header with premium styling"""
    # Elegant panel with gradient
    panel_rect = pygame.Rect(0, 0, WINDOW_WIDTH, 140)
    pygame.draw.rect(surface, PANEL_LUXURY, panel_rect)
    
    # Animated gold accent stripe
    stripe_offset = int(math.sin(time_offset * 0.002) * 5)
    for i in range(8):
        alpha = 255 - (i * 30)
        stripe_color = (*LUXURY_GOLD, alpha)
        stripe_surf = pygame.Surface((WINDOW_WIDTH, 1), pygame.SRCALPHA)
        stripe_surf.fill(stripe_color)
        surface.blit(stripe_surf, (0, 132 + i + stripe_offset), special_flags=pygame.BLEND_ALPHA_SDL2)
    
    # Decorative corner ornaments
    for corner_x in [80, WINDOW_WIDTH - 80]:
        pygame.draw.circle(surface, LUXURY_GOLD, (corner_x, 70), 4)
        pygame.draw.line(surface, LUXURY_GOLD, (corner_x - 40, 70), (corner_x - 10, 70), 2)
        pygame.draw.line(surface, LUXURY_GOLD, (corner_x + 40, 70), (corner_x + 10, 70), 2)
    
    # Aniluxury_info_panel(surface, last_note, vol):
    """Draw luxurious information panel with volume control"""
    panel_y = WINDOW_HEIGHT - 120
    panel_rect = pygame.Rect(0, panel_y, WINDOW_WIDTH, 120)
    pygame.draw.rect(surface, PANEL_LUXURY, panel_rect)
    
    # Gold accent line
    for i in range(5):
        alpha = 255 - (i * 50)
        line_surf = pygame.Surface((WINDOW_WIDTH, 1), pygame.SRCALPHA)
        line_surf.fill((*LUXURY_GOLD, alpha))
        surface.blit(line_surf, (0, panel_y + i), special_flags=pygame.BLEND_ALPHA_SDL2)
    
    # Instructions with icons
    inst1 = info_font.render("🎼 WHITE KEYS: A, S, D, F, G, H, J, K  |  BLACK KEYS: W, E, T, Y, U", True, TEXT_PLATINUM)
    inst1_rect = inst1.get_rect(center=(WINDOW_WIDTH // 2, panel_y + 30))
    surface.blit(inst1, inst1_rect)
    
    inst2 = info_font.render("🎵 Play beautiful melodies with elegant visual feedback", True, TEXT_SILVER)
    inst2_rect = inst2.get_rect(center=(WINDOW_WIDTH // 2, panel_y + 58))
    surface.blit(inst2, inst2_rect)
    
    # Volume control display
    vol_text = volume_font.render(f"🔊 Volume: {int(vol * 100)}%", True, LUXURY_GOLD)
    vol_rect = vol_text.get_rect(center=(WINDOW_WIDTH - 150, panel_y + 90))
    surface.blit(vol_text, vol_rect)
    
    # Volume control instructions
    vol_inst = volume_font.render("↑/↓ Keys", True, TEXT_SILVER)
    vol_inst_rect = vol_inst.get_rect(center=(WINDOW_WIDTH - 150, panel_y + 108))
    surface.blit(vol_inst, vol_inst_rect)
    
    # Currently playing note with glow
    if last_note:
        # Glow effect
        for radius in range(30, 0, -5):
            glow_alpha = int((radius / 30) * 60)
            glow_surf = pygame.Surface((300, 50), pygame.SRCALPHA)
            glow_rect = pygame.Rect((150 - radius, 25 - radius // 2), (radius * 2, radius))
            pygame.draw.ellipse(glow_surf, (*KEY_GLOW, glow_alpha), glow_rect)
            surface.blit(glow_surf, (WINDOW_WIDTH // 2 - 150, panel_y + 75), special_flags=pygame.BLEND_ALPHA_SDL2)
        
        note_display = info_font.render(f"♪ NOW PLAYING: {last_note} ♪", True, KEY_GLOW)
        note_rect = note_display.get_rect(center=(WINDOW_WIDTH // 2, panel_y + 90
            sparkle_alpha = 200 - (i * 40)
            pygame.draw.circle(surface, (*PEARL_WHITE, sparkle_alpha), 
                             (sparkle_x, title_rect.centery), 8 - i)
    
    # Elegant subtitle
    subtitle = subtitle_font.render("Premium Musical Experience | Full Octave C4 → C5", True, TEXT_PLATINUM)
    subtitle_rect = subtitle.get_rect(center=(WINDOW_WIDTH // 2, 100 + height - 2
    # Key label
    key_text = key_font.render(label, True, label_color)
    key_rect_center = key_text.get_rect(center=(x + width // 2, y + height - 60))
    surface.blit(key_text, key_rect_center)
    
    # Note name
    note_color = TEXT_SILVER if not is_pressed else KEY_GLOW
    note_text = note_font.render(note, True, note_color)
    note_rect_center = note_text.get_rect(center=(x + width // 2, y + height - 25
        self.vy += 0.1  # Gravity
        self.life -= 0.015
        self.size = max(1, self.size * 0.98)
        
    def draw(self, surface):
        if self.life > 0:
            alpha = int(self.life * 255)
            color_with_alpha = (*self.color, alpha)
            # Create a surface with per-pixel alpha
            particle_surf = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            pygame.draw.circle(particle_surf, color_with_alpha, (self.size, self.size), self.size)
            surface.blit(particle_surf, (int(self.x - self.size), int(self.y - self.size)), special_flags=pygame.BLEND_ALPHA_SDL2)
            return True
        return Fals
key_press_time = {}
last_played_note = None

def draw_gradient_background(surface):
    """Draw a beautiful gradient background"""
    for y in range(WINDOW_HEIGHT):
        ratio = y / WINDOW_HEIGHT
        r = int(BG_GRADIENT_TOP[0] + (BG_GRADIENT_BOTTOM[0] - BG_GRADIENT_TOP[0]) * ratio)
        g = int(BG_GRADIENT_TOP[1] + (BG_GRADIENT_BOTTOM[1] - BG_GRADIENT_TOP[1]) * ratio)
        b = int(BG_GRADIENT_TOP[2] + (BG_GRADIENT_BOTTOM[2] - BG_GRADIENT_TOP[2]) * ratio)
        pygame.draw.line(surface, (r, g, b), (0, y), (WINDOW_WIDTH, y))

def draw_wood_frame(surface, x, y, width, height):
    """Draw wooden piano frame"""
    pygame.draw.rect(surface, DARK_WOOD, (x - 20, y - 20, width + 40, height + 40), border_radius=15)
    pygame.draw.rect(surface, WOOD_BROWN, (x - 15, y - 15, width + 30, height + 30), border_radius=12)
    pygame.draw.rect(surface, DARK_WOOD, (x - 10, y - 10, width + 20, height + 20), 3, border_radius=8)

def draw_white_key(surface, x, y, width, height, label, note, is_pressed=False):
    """Draw a white piano key with realistic 3D effect"""
    # Shadow for depth
    shadow_rect = pygame.Rect(x + 4, y + 4, width, height)
    pygame.draw.rect(surface, (0, 0, 0), shadow_rect, border_radius=5)
    
    # Key body
    key_color = KEY_PRESSED if is_pressed else IVORY_WHITE
    key_rect = pygame.Rect(x, y, width, height)
    pygame.draw.rect(surface, key_color, key_rect, border_radius=5)
    
    # Key border and 3D effect
    pygame.draw.rect(surface, (220, 220, 220), key_rect, 2, border_radius=5)
    
    # Highlight on top for 3D effect
    if not is_pressed:
        highlight = pygame.Rect(x + 5, y + 5, width - 10, 15)
        pygame.draw.rect(surface, (255, 255, 255), highlight, border_radius=3)
    
    # Bottom gradient shadow
    for i in range(30):
        alpha = int(30 - i)
        color = (200 - alpha, 200 - alpha, 200 - alpha)
        pygame.draw.line(surface, color, (x + 5, y + height - 30 + i), (x + width - 5, y + height - 30 + i))
    
    # Key label (keyboard key)
    key_text = key_font.render(label, True, EBONY_BLACK if not is_pressed else PURE_WHITE)
    key_rect_center = key_text.get_rect(center=(x + width // 2, y + height - 50))
    surface.blit(key_text, key_rect_center)
    
    # Note name
    note_text = note_font.render(note, True, (100, 100, 100) if not is_pressed else (200, 255, 200))
    note_rect_center = note_text.get_rect(center=(x + width // 2, y + height - 20))
    surface.blit(note_text, note_rect_center)

def draw_black_key(surface, x, y, width, height, label, note, is_pressed=False):
    """Draw a black piano key"""
    # Key body
    key_color = BLACK_PRESSED if is_pressed else PIANO_BLACK
    key_rect = pygame.Rect(x, y, width, height)
    pygame.draw.rect(surface, key_color, key_rect, border_radius=4)
    
    # Highlight on top
    if not is_pressed:
        highlight = pygame.Rect(x + 3, y + 3, width - 6, 8)
        pygame.draw.rect(surface, (80, 80, 80), highlight, border_radius=2)
    
    # Border
    pygame.draw.rect(surface, EBONY_BLACK, key_rect, 2, border_radius=4)
    
    # Key label
    key_text = info_font.render(label, True, TEXT_WHITE if not is_pressed else LIGHT_GOLD)
    key_rect_center = key_text.get_rect(center=(x + width // 2, y + height - 30))
    surface.blit(key_text, key_rect_center)
    
    # Note name
    note_text = info_font.render(note, True, TEXT_GRAY if not is_pressed else LIGHT_GOLD)
    note_rect_center = note_text.get_rect(center=(x + width // 2, y + height - 10))
    surface.blit(note_text, note_rect_center)

def draw_header_panel(surface):
    """Draw professional header panel with title and info"""
    # Panel background
    panel_rect = pygame.Rect(0, 0, WINDOW_WIDTH, 120)
    pygame.draw.rect(surface, PANEL_BG, panel_rect)
    pygame.draw.rect(surface, GOLD, (0, 115, WINDOW_WIDTH, 5))
    
    # Title with shadow
    title_text = "🎹 Professional Virtual Piano"
    shadow = title_font.render(title_text, True, EBONY_BLACK)
    shadow_rect = shadow.get_rect(center=(WINDOW_WIDTH // 2 + 3, 43))
    surface.blit(shadow, shadow_rect)
    title = title_font.render(title_text, True, GOLD)
    title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 40))
    surface.blit(title, title_rect)
    
    # Subtitle
    subtitle = subtitle_font.render("Complete Musical Scale: C4 → C5 Octave", True, LIGHT_GOLD)
    subtitle_rect = subtitle.get_rect(center=(WINDOW_WIDTH // 2, 85))
    surface.blit(subtitle, subtitle_rect)

def draw_info_panel(surface, last_note):
    """Draw information panel at bottom"""
    # Panel background
    panel_y = WINDOW_HEIGHT - 100
    panel_rect = pygame.Rect(0, panel_y, WINDOW_WIDTH, 100)
    pygame.draw.rect(surface, PANEL_BG, panel_rect)
    pygame.draw.rect(surface, GOLD, (0, panel_y, WINDOW_WIDTH, 3))
    
    # Instructions
    inst1 = info_font.render("WHITE KEYS: A, S, D, F, G, H, J, K  |  BLACK KEYS: W, E, T, Y, U", True, TEXT_WHITE)
    inst1_rect = inst1.get_rect(center=(WINDOW_WIDTH // 2, panel_y + 25))
    surface.blit(inst1, inst1_rect)
    
    inst2 = info_font.render("Press keyboard keys to play notes | Full musical scale arrangement", True, TEXT_GRAY)
    inst2_rect = inst2.get_rect(center=(WINDOW_WIDTH // 2, panel_y + 50))
    surface.blit(inst2, inst2_rect)
    
    # Last played note indicator
    if last_note:
        note_display = info_font.render(f"♪ Playing: {last_note}", True, KEY_PRESSED)
        note_rect = note_display.get_rect(center=(WINDOW_WIDTH // 2, panel_y + 75))
        surface.blit(note_display, note_rect)

# Main game loop with luxury animations
clock = pygame.time.Clock()
running = True
start_time = pygame.time.get_ticks()

# Luxury Piano layout settings
WHITE_KEY_WIDTH = 110
WHITE_KEY_HEIGHT = 320
BLACK_KEY_WIDTH = 65
BLACK_KEY_HEIGHT = 200
PIANO_START_X = 200
PIANO_START_Y = 230

while running:
    current_time = pygame.time.get_ticks()
    time_offset = current_time - start_time
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            # Volume control
            if event.key == pygame.K_UP:
                volume = min(1.0, volume + 0.1)
                pygame.mixer.music.set_volume(volume)
            elif event.key == pygame.K_DOWN:
                volume = max(0.0, volume - 0.1)
                pygame.mixer.music.set_volume(volume)
            
            # Check white keys
            for key_data in white_keys:
                if event.key == key_data["key"]:
                    if sounds.get(event.key):
                        sounds[event.key].set_volume(volume)
                        sounds[event.key].play()
                        last_played_note = key_data["note"]
                    pressed_keys[event.key] = True
                    key_press_time[event.key] = current_time
                    key_press_intensity[event.key] = 1.0
                    
                    # Generate luxury particles
                    key_x = PIANO_START_X + key_data["pos"] * WHITE_KEY_WIDTH + WHITE_KEY_WIDTH // 2
                    key_y = PIANO_START_Y + 50
                    for _ in range(15):
                        particles.append(Particle(key_x, key_y, KEY_GLOW))
            
            # Check black keys
            for key_data in black_keys:
                if event.key == key_data["key"]:
                    pressed_keys[event.key] = True
                    key_press_time[event.key] = current_time
                    key_press_intensity[event.key] = 1.0
                    last_played_note = key_data["note"]
                    
                    # Generate purple particles for black keys
                    key_x = PIANO_START_X + key_data["after_pos"] * WHITE_KEY_WIDTH + WHITE_KEY_WIDTH
                    key_y = PIANO_START_Y + 30
                    for _ in range(12):
                        particles.append(Particle(key_x, key_y, BLACK_GLOW))
                    
        elif event.type == pygame.KEYUP:
            if event.key in pressed_keys:
                pressed_keys[event.key] = False
    
    # Smooth animation decay for key press intensity
    for key in list(key_press_intensity.keys()):
        key_press_intensity[key] *= 0.85  # Smooth fade out
        if key_press_intensity[key] < 0.01:
            del key_press_intensity[key]
    
    # Remove keys pressed more than 200ms ago
    for key in list(key_press_time.keys()):
        if current_time - key_press_time[key] > 200:
            if key in pressed_keys:
                pressed_keys[key] = False
            if key in key_press_time:
                del key_press_time[key]
    
    # Update particles
    particles = [p for p in particles if p.draw(screen)]
    for particle in particles:
        particle.update()
    
    # === LUXURY RENDERING ===
    draw_luxury_background(screen, time_offset)
    draw_luxury_header(screen, time_offset)
    
    # Calculate piano dimensions
    total_white_keys = len(white_keys)
    piano_width = total_white_keys * WHITE_KEY_WIDTH
    
    # Draw luxurious wooden frame
    draw_luxury_frame(screen, PIANO_START_X, PIANO_START_Y, piano_width, WHITE_KEY_HEIGHT)
    
    # Draw white keys with smooth animations
    for key_data in white_keys:
        x = PIANO_START_X + key_data["pos"] * WHITE_KEY_WIDTH
        is_pressed = pressed_keys.get(key_data["key"], False)
        intensity = key_press_intensity.get(key_data["key"], 0)
        draw_white_key(screen, x, PIANO_START_Y, WHITE_KEY_WIDTH, WHITE_KEY_HEIGHT, 
                      key_data["label"], key_data["note"], is_pressed, intensity)
    
    # Draw black keys with glow effects
    for key_data in black_keys:
        x = PIANO_START_X + key_data["after_pos"] * WHITE_KEY_WIDTH + WHITE_KEY_WIDTH - (BLACK_KEY_WIDTH // 2)
        is_pressed = pressed_keys.get(key_data["key"], False)
        intensity = key_press_intensity.get(key_data["key"], 0)
        draw_black_key(screen, x, PIANO_START_Y, BLACK_KEY_WIDTH, BLACK_KEY_HEIGHT,
                      key_data["label"], key_data["note"], is_pressed, intensity)
    
    # Draw particles on top
    for particle in particles:
        particle.draw(screen)
    
    # Draw luxury info panel
    draw_luxury_info_panel(screen, last_played_note, volume)
    
    # Update display with smooth 60 FPS
    pygame.display.flip()
    clock.tick(60)

# Cleanup
pygame.quit()
sys.exit()
