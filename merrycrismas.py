import tkinter as tk
import time
import math
import random

LYRICS = [
    (0,   "I want one ticket out of your heavy gaze"),
    (4,   "I want one ticket off of your carousel"),
    (9,   "But you should kqqqqqqqqqqqqqqqqqqqqqqqqqnow that I die slow"),
    (13,  "Running through the halls of your haunted home"),
    (18,  "And the toughest part is that we both know"),
    (22,  "What happened to you"),
    (24,  "Why you're out on your own"),
    (26,  "Merry Christmas, please don't call"),
    (31,  "Merry Christmas, I'm not yours at all"),
    (36,  "Merry Christmas, please don't call me"),
    (41,  "Please don't call me"),
    (45,  "Please don't call me"),
    (49,  "Please don't call me"),
]

BOX_W, BOX_H = 300, 250
FONT = ("Helvetica", 22, "bold")
BG_COLOR = "#8A0000"
FG_COLOR = "#FFFFFF"
RISE_SPEED = 67
BOTTOM_SPAWN_OFFSET = 150

# --- PENGATURAN SALJU ---
SNOWFLAKE_CHARS = [ "✻",]
SNOW_FONT_SIZES = [14, 20, 26, 32]
SNOW_COLORS = ["#FFFFFF", "#E0F7FA", "#E3F2FD", "#B3E5FC", "#F5F5F5"] 
SNOW_MIN_SPAWN_GAP = 0.25
SNOW_MAX_SPAWN_GAP = 0.7
SNOW_SPEED_RANGE = (30, 85)
SNOW_WOBBLE_AMP_RANGE = (10, 40)
SNOW_WOBBLE_FREQ_RANGE = (0.8, 2.2)
SNOW_SPAWN_TAIL_BUFFER = 8

class LyricCard:
    def __init__(self, parent, text, x, y, bg_color=BG_COLOR, fg_color=FG_COLOR):
        self.win = tk.Toplevel(parent)
        self.win.overrideredirect(True)
        self.win.attributes("-topmost", True)
        self.win.configure(bg=bg_color)
        self.win.geometry(f"{BOX_W}x{BOX_H}+{int(x)}+{int(y)}")
        self.win.resizable(False, False)

        self.full_text = text
        self.label = tk.Label(
            self.win, text="", font=FONT, bg=bg_color, fg=fg_color,
            wraplength=BOX_W - 25, justify="center"
        )
        self.label.pack(expand=True, fill="both", padx=15, pady=15)

        self.typewriter_index = 0
        self.typewriter()
        self.x = x
        self.y = float(y)

    def rise(self, dy):
        self.y -= dy
        self.win.geometry(f"{BOX_W}x{BOX_H}+{int(self.x)}+{int(self.y)}")

    def is_offscreen(self):
        return self.y + BOX_H < -50

    def typewriter(self):
        if self.typewriter_index <= len(self.full_text):
            self.label.config(text=self.full_text[:self.typewriter_index])
            self.typewriter_index += 1
            self.win.after(100, self.typewriter)

class Snowflake:
    def __init__(self, parent, screen_w, screen_h):
        self.win = tk.Toplevel(parent)
        self.win.overrideredirect(True)
        self.win.attributes("-topmost", True)

        try:
            self.win.attributes("-transparentcolor", "#000000")
            self.win.attributes("-alpha", 0.88)
        except tk.TclError:
            pass

        char = random.choice(SNOWFLAKE_CHARS)
        size = random.choice(SNOW_FONT_SIZES)
        color = random.choice(SNOW_COLORS)

        self.win.configure(bg="#000000") 
        label = tk.Label(
            self.win, text=char, font=("Helvetica", size, "bold"),
            bg="#000000", fg=color
        )
        label.pack(padx=3, pady=3)

        self.screen_h = screen_h
        self.base_x = random.uniform(10, max(10, screen_w - 60))
        self.y = float(screen_h + random.uniform(0, 120))
        self.spawn_time = time.time()
        self.wobble_phase = random.uniform(0, math.tau)
        self.wobble_freq = random.uniform(*SNOW_WOBBLE_FREQ_RANGE)
        self.wobble_amp = random.uniform(*SNOW_WOBBLE_AMP_RANGE)
        self.speed = random.uniform(*SNOW_SPEED_RANGE)
        self._update_pos()

    def _update_pos(self):
        t = time.time() - self.spawn_time
        x = self.base_x + math.sin(t * self.wobble_freq + self.wobble_phase) * self.wobble_amp
        self.win.geometry(f"+{int(x)}+{int(self.y)}")

    def rise(self, dt):
        self.y -= self.speed * dt
        self._update_pos()

    def is_offscreen(self):
        return self.y < -60

    def destroy(self):
        try:
            self.win.destroy()
        except tk.TclError:
            pass

# --- ANIMASI JS-STYLE (YANG LEBIH MIRIP DENGAN FOTO) ---
class BottomNeonPlantAnimation:
    def __init__(self, parent, screen_w, screen_h):
        self.win = tk.Toplevel(parent)
        self.win.overrideredirect(True)
        self.win.attributes("-topmost", True)

        # Ukuran kanvas dinaikkan agar lebih luas
        self.width = 600
        self.height = 450
        x = (screen_w - self.width) // 2
        y = screen_h - self.height
        self.win.geometry(f"{self.width}x{self.height}+{int(x)}+{int(y)}")

        try:
            self.win.attributes("-transparentcolor", "#000000")
        except tk.TclError:
            pass
        self.win.configure(bg="#000000")

        self.canvas = tk.Canvas(self.win, width=self.width, height=self.height, bg="#000000", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.growth = 0.0  
        self.time_elapsed = 0.0
        
        # Kunang-kunang di atas
        self.fireflies = [{"x": random.uniform(150, 450), "y": random.uniform(20, 150), 
                           "offset": random.uniform(0, 10), "speed": random.uniform(0.5, 1.5),
                           "color": random.choice(["#FFFF00", "#00FFFF", "#FFFFFF"])} 
                          for _ in range(25)]

    def draw_glow_line(self, coords, outer_color, inner_color, width, smooth=True):
        # Trik membuat glow di Tkinter dengan menumpuk garis tebal & tipis
        self.canvas.create_line(*coords, fill=outer_color, width=width+4, smooth=smooth)
        self.canvas.create_line(*coords, fill=inner_color, width=max(1, width-2), smooth=smooth)

    def draw_glowing_leaf(self, x, y, w, h, is_left=True, scale=1.0):
        # Menggambar daun oval yang ditumpuk agar terlihat seperti ada gradasi cahayanya
        w = w * scale
        h = h * scale
        offset = -w if is_left else w
        
        # Outer glow (Gelap)
        self.canvas.create_oval(x, y, x + offset*2, y - h, fill="#004444", outline="")
        # Inner leaf (Terang)
        self.canvas.create_oval(x + offset*0.2, y - h*0.1, x + offset*1.8, y - h*0.9, fill="#00AAAA", outline="#00FFFF")

    def update_animation(self, dt):
        self.time_elapsed += dt
        if self.growth < 1.0:
            self.growth = min(1.0, self.growth + dt * 0.15) 
        self.draw_scene()

    def draw_scene(self):
        self.canvas.delete("all")
        base_y = self.height
        cx = self.width // 2

        # Efek Angin (Bunga bergoyang ke kiri-kanan)
        wind_offset = math.sin(self.time_elapsed) * 15

        # 1. RUMPUT HIJAU NEON (Di Kiri & Kanan)
        grass_positions = [-200, -150, -100, 100, 150, 200]
        for gx in grass_positions:
            h = random.uniform(80, 180) * self.growth
            bend = -30 if gx < 0 else 30
            coords = [cx + gx, base_y, cx + gx + bend*0.5, base_y - h*0.5, cx + gx + bend, base_y - h]
            self.draw_glow_line(coords, "#003300", "#00FF33", 3)

        # 2. BATANG & DAUN UTAMA
        # Format: (Target X, Target Y, Control X, daun_y_positions)
        stems = [
            (cx - 100, base_y - 220, cx - 40, [0.3, 0.6]), # Kiri
            (cx, base_y - 320, cx, [0.2, 0.5, 0.8]),       # Tengah (Tinggi)
            (cx + 100, base_y - 250, cx + 50, [0.4, 0.7])  # Kanan
        ]

        for i, (tx, ty, cp_x, leaf_spots) in enumerate(stems):
            # Posisi tumbuh dengan tambahan angin (wind_offset)
            current_tx = cx + (tx + wind_offset - cx) * self.growth
            current_ty = base_y - (base_y - ty) * self.growth
            current_cpx = cx + (cp_x + (wind_offset*0.5) - cx) * self.growth
            
            # Gambar Batang Bercahaya
            coords = [cx, base_y, current_cpx, current_ty + 50, current_tx, current_ty]
            self.draw_glow_line(coords, "#004455", "#00E5FF", 5)

            # Gambar Daun Sepanjang Batang
            for spot in leaf_spots:
                if self.growth > spot:
                    leaf_scale = (self.growth - spot) * 1.5
                    lx = cx + (current_cpx - cx) * spot
                    ly = base_y - (base_y - ty) * spot
                    
                    self.draw_glowing_leaf(lx, ly, 25, 40, is_left=True, scale=leaf_scale)
                    self.draw_glowing_leaf(lx, ly, 25, 40, is_left=False, scale=leaf_scale)

            # 3. KELOPAK BUNGA BERCRAYA (Di Ujung Batang)
            if self.growth > 0.8:
                scale = (self.growth - 0.8) * 5
                
                # Petal Glow Layer 1 (Gelap & Lebar)
                self.canvas.create_oval(current_tx - 35*scale, current_ty - 20*scale, current_tx + 35*scale, current_ty + 20*scale, fill="", outline="#006688", width=4)
                
                # Petal Layer 2 (Cyan Solid Transparan illusion)
                pw, ph = 28 * scale, 16 * scale
                self.canvas.create_oval(current_tx - pw, current_ty - ph, current_tx, current_ty + ph, fill="#0088AA", outline="#00FFFF") # Kiri
                self.canvas.create_oval(current_tx, current_ty - ph, current_tx + pw, current_ty + ph, fill="#0088AA", outline="#00FFFF") # Kanan
                self.canvas.create_oval(current_tx - ph*1.5, current_ty - pw*1.2, current_tx + ph*1.5, current_ty, fill="#0088AA", outline="#00FFFF") # Atas
                
                # Inti Bunga Bercahaya (Putik Putih-Kuning)
                self.canvas.create_oval(current_tx - 10*scale, current_ty - 6*scale, current_tx + 10*scale, current_ty + 6*scale, fill="#FFFFFF", outline="#FFFF00", width=2)
                self.canvas.create_oval(current_tx - 4*scale, current_ty - 2*scale, current_tx + 4*scale, current_ty + 2*scale, fill="#FFFFBB", outline="")

        # 4. KUNANG-KUNANG / DEBU BINTANG BERCRAYA
        if self.growth > 0.6:
            for f in self.fireflies:
                # Gerakan melayang memutar pelan
                fx = f["x"] + math.sin(self.time_elapsed * f["speed"] + f["offset"]) * 20
                fy = f["y"] + math.cos(self.time_elapsed * f["speed"] * 0.7 + f["offset"]) * 10
                
                # Glow effect partikel
                self.canvas.create_oval(fx-4, fy-4, fx+4, fy+4, fill="", outline=f["color"])
                self.canvas.create_oval(fx-1.5, fy-1.5, fx+1.5, fy+1.5, fill="#FFFFFF", outline="")


class LyricFloatApp:
    def __init__(self, root):
        self.root = root
        self.screen_w = root.winfo_screenwidth()
        self.screen_h = root.winfo_screenheight()

        self.next_lyric_idx = 0
        self.boxes = []
        self.last_frame_time = None
        self.current_side = "left"

        self.snowflakes = []
        self.next_snow_spawn_time = 0.0
        self.last_lyric_time = LYRICS[-1][0] if LYRICS else 0

        self.plant_anim = BottomNeonPlantAnimation(self.root, self.screen_w, self.screen_h)
        self.start() 

    def random_safe_x(self):
        center_x = self.screen_w // 2
        spacing = BOX_W + 60
        left_x = center_x - spacing
        right_x = center_x + 60

        if self.current_side == "left":
            self.current_side = "right"
            return left_x
        else:
            self.current_side = "left"
            return right_x

    def start(self):
        self.root.iconify()
        self.start_time = time.time()
        self.last_frame_time = self.start_time
        self.next_snow_spawn_time = self.start_time 
        self.tick()

    def _maybe_spawn_snowflake(self, now, elapsed):
        if elapsed > self.last_lyric_time + SNOW_SPAWN_TAIL_BUFFER:
            return

        if now >= self.next_snow_spawn_time:
            snowflake = Snowflake(self.root, self.screen_w, self.screen_h)
            self.snowflakes.append(snowflake)
            self.next_snow_spawn_time = now + random.uniform(
                SNOW_MIN_SPAWN_GAP, SNOW_MAX_SPAWN_GAP
            )

    def tick(self):
        now = time.time()
        elapsed = now - self.start_time
        dt = now - self.last_frame_time
        self.last_frame_time = now

        self.plant_anim.update_animation(dt)

        while (self.next_lyric_idx < len(LYRICS)
               and LYRICS[self.next_lyric_idx][0] <= elapsed):
            t, text = LYRICS[self.next_lyric_idx]
            x = self.random_safe_x()
            y = self.screen_h - BOX_H - BOTTOM_SPAWN_OFFSET
            
            # Logika warna kotak selang-seling (Merah - Putih)
            if self.next_lyric_idx % 2 == 0:
                card_bg = "#8A0000"  # Merah
                card_fg = "#FFFFFF"  # Putih
            else:
                card_bg = "#FFFFFF"  # Putih
                card_fg = "#8A0000"  # Merah

            box = LyricCard(self.root, text, x, y, bg_color=card_bg, fg_color=card_fg)
            self.boxes.append(box)
            self.next_lyric_idx += 1

        dy = RISE_SPEED * dt
        for box in self.boxes:
            box.rise(dy)

        still_visible = []
        for box in self.boxes:
            if box.is_offscreen():
                try:
                    box.win.destroy()
                except tk.TclError:
                    pass
            else:
                still_visible.append(box)
        self.boxes = still_visible

        self._maybe_spawn_snowflake(now, elapsed)
        for snowflake in self.snowflakes:
            snowflake.rise(dt)

        still_floating_snow = []
        for snowflake in self.snowflakes:
            if snowflake.is_offscreen():
                snowflake.destroy()
            else:
                still_floating_snow.append(snowflake)
        self.snowflakes = still_floating_snow

        if self.next_lyric_idx < len(LYRICS) or self.boxes or self.snowflakes:
            self.root.after(16, self.tick)

if __name__ == "__main__":
    root = tk.Tk()
    app = LyricFloatApp(root)
    root.mainloop()