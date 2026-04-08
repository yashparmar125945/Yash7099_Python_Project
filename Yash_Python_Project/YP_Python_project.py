"""
╔══════════════════════════════════════════════════════════════╗
║     GUJARAT BUS BOOKING SYSTEM  —  NEON CYBERPUNK EDITION   ║
║                     Full GUI · Dark Theme                    ║
╚══════════════════════════════════════════════════════════════╝
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json, os, math, random, time
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib import gridspec
import numpy as np

# ═══════════════════════════════════════════════════════════════
#  NEON PALETTE
# ═══════════════════════════════════════════════════════════════
BG       = "#050810"
DEEP     = "#080C18"
PANEL    = "#0C1220"
CARD     = "#0F1629"
CARD2    = "#131B33"
NEON_C   = "#00F5FF"   # cyan
NEON_G   = "#00FF88"   # green
NEON_P   = "#BF5FFF"   # purple
NEON_O   = "#FF8C00"   # orange
NEON_R   = "#FF2D55"   # red
NEON_Y   = "#FFE600"   # yellow
WHITE    = "#E8F4FF"
MUTED    = "#4A5D7A"
BORDER   = "#1A2540"
GLOW_C   = "#003344"
GLOW_P   = "#220044"
GLOW_G   = "#003322"

# ═══════════════════════════════════════════════════════════════
#  ADMIN PASSWORD MANAGEMENT
# ═══════════════════════════════════════════════════════════════
PASSWORD_FILE    = "admin_password.json"
DEFAULT_PASSWORD = "admin123"
SECRET_ANSWER    = "gujarat"   # answer to the security question

def load_admin_password():
    if os.path.exists(PASSWORD_FILE):
        with open(PASSWORD_FILE, "r") as f:
            return json.load(f).get("password", DEFAULT_PASSWORD)
    return DEFAULT_PASSWORD

def save_admin_password(new_pwd):
    with open(PASSWORD_FILE, "w") as f:
        json.dump({"password": new_pwd}, f)

ADMIN_PASSWORD_STORE = {"value": load_admin_password()}

DATA_FILE = "bus_data.json"

# ═══════════════════════════════════════════════════════════════
#  DATA
# ═══════════════════════════════════════════════════════════════
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {
        "buses": [
            {"id":"GJ001","route":"Ahmedabad to Surat",      "seats":40,"available":35,"type":"AC",    "price":350},
            {"id":"GJ002","route":"Surat to Vadodara",        "seats":45,"available":40,"type":"Non-AC","price":150},
            {"id":"GJ003","route":"Vadodara to Rajkot",       "seats":36,"available":30,"type":"AC",    "price":280},
            {"id":"GJ004","route":"Rajkot to Bhavnagar",      "seats":50,"available":44,"type":"Non-AC","price":120},
            {"id":"GJ005","route":"Ahmedabad to Gandhinagar", "seats":30,"available":25,"type":"AC",    "price":80 },
            {"id":"GJ006","route":"Surat to Navsari",         "seats":40,"available":38,"type":"Non-AC","price":90 },
            {"id":"GJ007","route":"Ahmedabad to Rajkot",      "seats":45,"available":38,"type":"AC",    "price":420},
            {"id":"GJ008","route":"Rajkot to Jamnagar",       "seats":35,"available":28,"type":"Non-AC","price":110},
        ],
        "bookings": [
            {"booking_id":"BK001","name":"Ranveer Singh",    "bus_id":"GJ001","seats":2,"date":"2025-04-10","payment":"Online","total":700, "status":"Confirmed"},
            {"booking_id":"BK002","name":"Deepika Padukone", "bus_id":"GJ003","seats":1,"date":"2025-04-11","payment":"Cash",  "total":280, "status":"Confirmed"},
            {"booking_id":"BK003","name":"Shah Rukh Khan",   "bus_id":"GJ007","seats":3,"date":"2025-04-12","payment":"Online","total":1260,"status":"Confirmed"},
            {"booking_id":"BK004","name":"Alia Bhatt",       "bus_id":"GJ002","seats":2,"date":"2025-04-10","payment":"Cash",  "total":300, "status":"Confirmed"},
            {"booking_id":"BK005","name":"Ranbir Kapoor",    "bus_id":"GJ005","seats":1,"date":"2025-04-13","payment":"Online","total":80,  "status":"Confirmed"},
            {"booking_id":"BK006","name":"Katrina Kaif",     "bus_id":"GJ004","seats":2,"date":"2025-04-14","payment":"Cash",  "total":240, "status":"Confirmed"},
            {"booking_id":"BK007","name":"Salman Khan",      "bus_id":"GJ001","seats":4,"date":"2025-04-15","payment":"Online","total":1400,"status":"Confirmed"},
            {"booking_id":"BK008","name":"Priyanka Chopra",  "bus_id":"GJ006","seats":1,"date":"2025-04-11","payment":"Online","total":90,  "status":"Confirmed"},
            {"booking_id":"BK009","name":"Akshay Kumar",     "bus_id":"GJ003","seats":2,"date":"2025-04-16","payment":"Cash",  "total":560, "status":"Confirmed"},
            {"booking_id":"BK010","name":"Kareena Kapoor",   "bus_id":"GJ008","seats":3,"date":"2025-04-12","payment":"Online","total":330, "status":"Confirmed"},
        ],
        "booking_counter": 11
    }

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

# ═══════════════════════════════════════════════════════════════
#  ANIMATED PARTICLE CANVAS
# ═══════════════════════════════════════════════════════════════
class ParticleCanvas(tk.Canvas):
    def __init__(self, parent, h=220, **kw):
        super().__init__(parent, height=h, bg="#050810", highlightthickness=0, **kw)
        self._particles = []
        self._stars     = []
        self._running   = False
        self._init_stars()
        self._init_particles()

    def _init_stars(self):
        for _ in range(80):
            self._stars.append({
                "x": random.random(),
                "y": random.random(),
                "r": random.uniform(0.5, 2.0),
                "bright": random.random(),
                "speed": random.uniform(0.002, 0.008),
                "phase": random.uniform(0, math.pi * 2),
            })

    def _init_particles(self):
        colors = [NEON_C, NEON_G, NEON_P, NEON_O, "#00AAFF"]
        for _ in range(28):
            self._particles.append({
                "x": random.random(),
                "y": random.random(),
                "vx": random.uniform(-0.0008, 0.0008),
                "vy": random.uniform(-0.0012, -0.0003),
                "r": random.uniform(1.5, 4.0),
                "color": random.choice(colors),
                "alpha": random.random(),
                "life": random.random(),
            })

    def start(self):
        self.after(100, self._draw_static)
        self.bind("<Configure>", lambda e: self._draw_static())

    def stop(self):
        pass

    def _draw_static(self):
        self.delete("all")
        self.update_idletasks()
        VW = self.winfo_width()
        if VW < 100:
            VW = self.master.winfo_width() or 1150
        H  = self.winfo_height() or 220
        W  = 3000

        # ── solid fill
        self.create_rectangle(0, 0, W, H, fill="#050810", outline="")

        # ── gradient background
        for i in range(H):
            t = i / H
            r = int(5  + t * 6)
            g = int(8  + t * 10)
            b = int(16 + t * 20)
            self.create_line(0, i, W, i, fill=f"#{r:02x}{g:02x}{b:02x}")

        # ── grid lines (faint)
        grid_col = "#0A1828"
        for gx in range(0, W, 55):
            self.create_line(gx, 0, gx, H, fill=grid_col, width=1)
        for gy in range(0, H, 55):
            self.create_line(0, gy, W, gy, fill=grid_col, width=1)

        # ── static road line
        y_road = int(H * 0.72)
        for seg in range(0, W, 60):
            self.create_line(seg, y_road, seg+40, y_road, fill=NEON_C, width=2)

        # ── static bus silhouette (uses visible width)
        bx = int(VW * 0.08)
        by = y_road - 26
        self._draw_bus(bx, by)

        # ── title centered on canvas
        cx = VW // 2
        self.create_text(cx, int(H * 0.30),
                         text="GUJARAT BUS BOOKING SYSTEM",
                         font=("Courier New", 24, "bold"),
                         fill=NEON_C, anchor="center")

    def _draw_bus(self, bx, by):
        # body
        self.create_rectangle(bx, by, bx+70, by+24,
                              fill="#0A2040", outline=NEON_C, width=1)
        # roof
        self.create_rectangle(bx+4, by-8, bx+66, by+2,
                              fill="#071830", outline=NEON_C, width=1)
        # windows
        for wx in [8, 22, 36, 50]:
            self.create_rectangle(bx+wx, by-6, bx+wx+10, by+0,
                                  fill=NEON_C, outline="", stipple="gray50")
        # wheels
        for wx in [10, 52]:
            self.create_oval(bx+wx, by+20, bx+wx+14, by+34,
                            fill="#0A1020", outline=NEON_C, width=1)
            self.create_oval(bx+wx+3, by+23, bx+wx+11, by+31,
                            fill=NEON_C, outline="")
        # headlight
        self.create_oval(bx+62, by+6, bx+72, by+14,
                        fill=NEON_Y, outline="")
        # exhaust trail
        for i in range(5):
            ex = bx - 8 - i * 7
            ey = by + 18
            sz = 3 - i * 0.4
            alpha = ["gray75","gray50","gray50","gray25","gray12"][i]
            self.create_oval(ex-sz, ey-sz, ex+sz, ey+sz,
                            fill=MUTED, outline="", stipple=alpha)


# ═══════════════════════════════════════════════════════════════
#  GLOWING NEON BUTTON
# ═══════════════════════════════════════════════════════════════
class NeonButton(tk.Canvas):
    def __init__(self, parent, text, command, color=NEON_C, w=220, h=44, **kw):
        super().__init__(parent, width=w, height=h, bg=PANEL,
                        highlightthickness=0, cursor="hand2", **kw)
        self.command = command
        self.color   = color
        self.txt     = text
        self.w, self.h = w, h
        self._hover  = False
        self._draw()
        self.bind("<Enter>",    self._on_enter)
        self.bind("<Leave>",    self._on_leave)
        self.bind("<Button-1>", self._on_click)

    def _hex_to_rgb(self, h):
        h = h.lstrip("#")
        return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

    def _dim(self, h, factor=0.3):
        r,g,b = self._hex_to_rgb(h)
        return f"#{int(r*factor):02x}{int(g*factor):02x}{int(b*factor):02x}"

    def _draw(self):
        self.delete("all")
        w, h = self.w, self.h
        col  = self.color
        glow = self._dim(col, 0.25)
        bg   = self._dim(col, 0.06) if not self._hover else self._dim(col, 0.14)

        # outer glow rectangle
        for off, stip in [(4,"gray12"),(2,"gray25")]:
            self.create_rectangle(off, off, w-off, h-off,
                                 fill="", outline=glow, width=2)
        # background fill
        self.create_rectangle(3, 3, w-3, h-3, fill=bg, outline=col, width=2)
        # corner accents
        sz = 7
        for cx, cy, dx, dy in [(3,3,1,1),(w-3,3,-1,1),(3,h-3,1,-1),(w-3,h-3,-1,-1)]:
            self.create_line(cx, cy, cx+dx*sz, cy, fill=col, width=2)
            self.create_line(cx, cy, cx, cy+dy*sz, fill=col, width=2)
        # scanline stripe
        if self._hover:
            for y in range(4, h-4, 6):
                self.create_line(4, y, w-4, y, fill=col, stipple="gray12")
        # text
        self.create_text(w//2, h//2, text=self.txt,
                        font=("Courier New", 11, "bold"),
                        fill=col if not self._hover else WHITE)

    def _on_enter(self, e):
        self._hover = True;  self._draw()

    def _on_leave(self, e):
        self._hover = False; self._draw()

    def _on_click(self, e):
        self._hover = False; self._draw()
        self.after(80, self.command)


# ═══════════════════════════════════════════════════════════════
#  NEON ENTRY FIELD
# ═══════════════════════════════════════════════════════════════
def neon_entry(parent, label, row, show="", width=26, color=NEON_C):
    tk.Label(parent, text=label, bg=CARD, fg=MUTED,
             font=("Courier New", 10)).grid(
             row=row, column=0, sticky="w", padx=(18,8), pady=8)
    var = tk.StringVar()
    frm = tk.Frame(parent, bg=color, padx=1, pady=1)
    frm.grid(row=row, column=1, sticky="w", padx=(0,18), pady=8)
    ent = tk.Entry(frm, textvariable=var, bg="#080F1E", fg=color,
                  font=("Courier New", 11), relief="flat", bd=0,
                  insertbackground=color, width=width, show=show,
                  highlightthickness=0)
    ent.pack(ipady=7, ipadx=6)
    ent.bind("<FocusIn>",  lambda e: frm.config(bg=WHITE))
    ent.bind("<FocusOut>", lambda e: frm.config(bg=color))
    return var


# ═══════════════════════════════════════════════════════════════
#  NEON TABLE
# ═══════════════════════════════════════════════════════════════
def neon_table(parent, columns, rows_data, col_widths=None, accent=NEON_C):
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Neon.Treeview",
        background="#080F1E", foreground=WHITE,
        fieldbackground="#080F1E", borderwidth=0,
        rowheight=32, font=("Courier New", 10))
    style.configure("Neon.Treeview.Heading",
        background=CARD2, foreground=accent,
        font=("Courier New", 10, "bold"), relief="flat",
        borderwidth=0)
    style.map("Neon.Treeview",
        background=[("selected", GLOW_C)],
        foreground=[("selected", NEON_C)])

    # outer glow frame
    outer = tk.Frame(parent, bg=accent, padx=1, pady=1)
    outer.pack(fill="both", expand=True, padx=12, pady=4)
    mid = tk.Frame(outer, bg=BORDER, padx=1, pady=1)
    mid.pack(fill="both", expand=True)
    inner = tk.Frame(mid, bg="#080F1E")
    inner.pack(fill="both", expand=True)

    tree = ttk.Treeview(inner, columns=columns, show="headings", style="Neon.Treeview")
    vsb  = ttk.Scrollbar(inner, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=vsb.set)

    for i, col in enumerate(columns):
        w = col_widths[i] if col_widths else 120
        tree.heading(col, text=f"  {col}")
        tree.column(col, width=w, anchor="center")

    colors = ["#080F1E", "#0A1428"]
    for i, row in enumerate(rows_data):
        tag = f"r{i%2}"
        tree.insert("", "end", values=row, tags=(tag,))
    tree.tag_configure("r0", background="#080F1E")
    tree.tag_configure("r1", background="#0A1428")

    tree.pack(side="left", fill="both", expand=True)
    vsb.pack(side="right", fill="y")
    return tree


# ═══════════════════════════════════════════════════════════════
#  SECTION HEADER
# ═══════════════════════════════════════════════════════════════
def section_header(parent, text, color=NEON_C):
    cv = tk.Canvas(parent, height=54, bg=PANEL, highlightthickness=0)
    cv.pack(fill="x")
    cv.update_idletasks()
    W = cv.winfo_width() or 1150

    # background
    for i in range(54):
        t = i / 54
        r = int(8  + t * 4)
        g = int(12 + t * 8)
        b = int(24 + t * 12)
        cv.create_line(0, i, max(W,1150), i, fill=f"#{r:02x}{g:02x}{b:02x}")

    # side decorations
    for x, dx in [(0,1),(max(W,1150),-1)]:
        for off in [0,4,8]:
            cv.create_line(x, 0+off, x+dx*60, 0+off,
                          fill=color, width=1, stipple="gray50")

    # corner brackets
    sz = 12
    for cx2, dx2 in [(6,1),(max(W,1150)-6,-1)]:
        cv.create_line(cx2, 6,      cx2+dx2*sz, 6,      fill=color, width=2)
        cv.create_line(cx2, 6,      cx2,        6+sz,   fill=color, width=2)
        cv.create_line(cx2, 54-6,   cx2+dx2*sz, 54-6,   fill=color, width=2)
        cv.create_line(cx2, 54-6,   cx2,        54-14,  fill=color, width=2)

    # glow text
    cx = max(W,1150)//2
    cv.create_text(cx, 27, text=text,
                  font=("Courier New", 15, "bold"), fill=color)

    # bottom neon line
    tk.Frame(parent, bg=color, height=2).pack(fill="x")
    return cv


# ═══════════════════════════════════════════════════════════════
#  STAT CARD
# ═══════════════════════════════════════════════════════════════
class StatCard(tk.Canvas):
    def __init__(self, parent, label, value, color, icon, **kw):
        super().__init__(parent, width=230, height=100,
                        bg=PANEL, highlightthickness=0, **kw)
        self.label = label; self.value = value
        self.color = color; self.icon  = icon
        self._t = 0; self._draw()

    def _draw(self):
        self.delete("all")
        W, H = 230, 100
        glow_dim = self.color

        # bg gradient
        for i in range(H):
            t = i/H
            r = int(12 + t*4); g = int(18 + t*8); b = int(36 + t*12)
            self.create_line(0,i,W,i, fill=f"#{r:02x}{g:02x}{b:02x}")

        # border glow
        self.create_rectangle(1,1,W-1,H-1, fill="", outline=self.color, width=2)
        self.create_rectangle(4,4,W-4,H-4, fill="", outline=self.color,
                             width=1, stipple="gray25")
        # corner ticks
        for cx2,dx2 in [(2,1),(W-2,-1)]:
            self.create_line(cx2,2,cx2+dx2*16,2, fill=self.color, width=2)
            self.create_line(cx2,2,cx2,18,       fill=self.color, width=2)
            self.create_line(cx2,H-2,cx2+dx2*16,H-2, fill=self.color, width=2)
            self.create_line(cx2,H-2,cx2,H-18,       fill=self.color, width=2)

        # icon
        self.create_text(22, H//2, text=self.icon,
                        font=("Courier New",22), fill=self.color, anchor="w")
        # value
        self.create_text(W//2+20, 36, text=str(self.value),
                        font=("Courier New",18,"bold"), fill=WHITE, anchor="center")
        # label
        self.create_text(W//2+20, 65, text=self.label,
                        font=("Courier New",9), fill=MUTED, anchor="center")
        # top badge
        badge_w = 8
        self.create_rectangle(W-badge_w-2,2,W-2,badge_w+2,
                             fill=self.color, outline="")


# ═══════════════════════════════════════════════════════════════
#  RECEIPT POPUP
# ═══════════════════════════════════════════════════════════════
def show_receipt_popup(root, title_text, lines, color, btn_text, on_close):
    pop = tk.Toplevel(root)
    pop.title(title_text)
    pop.configure(bg=DEEP)
    pop.resizable(False, False)
    pop.transient(root)
    pop.update_idletasks()
    # center on screen
    sw = pop.winfo_screenwidth()
    sh = pop.winfo_screenheight()
    pop.geometry(f"500x490+{(sw-500)//2}+{(sh-490)//2}")
    pop.lift()
    pop.focus_force()
    pop.grab_set()

    # neon top bar
    tk.Frame(pop, bg=color, height=8).pack(fill="x")

    # title
    tk.Label(pop, text=title_text, bg=DEEP, fg=color,
             font=("Courier New",16,"bold")).pack(pady=(16,4))

    # separator line
    tk.Frame(pop, bg=color, height=2).pack(fill="x", padx=20)

    # receipt body
    body = tk.Frame(pop, bg=CARD, padx=0, pady=0,
                   highlightthickness=1, highlightcolor=color,
                   highlightbackground=color)
    body.pack(padx=20, pady=10, fill="both", expand=True)
    tk.Frame(body, bg=color, height=2).pack(fill="x")

    for key, val, vcol in lines:
        row = tk.Frame(body, bg=CARD)
        row.pack(fill="x", padx=18, pady=3)
        tk.Label(row, text=key, bg=CARD, fg=MUTED,
                font=("Courier New",10), width=16, anchor="w").pack(side="left")
        tk.Label(row, text=":  " + val, bg=CARD, fg=vcol or WHITE,
                font=("Courier New",10,"bold"), anchor="w").pack(side="left")

    def close():
        pop.grab_release()
        pop.destroy()
        on_close()

    pop.protocol("WM_DELETE_WINDOW", close)
    btn_f = tk.Frame(pop, bg=DEEP)
    btn_f.pack(pady=12)
    NeonButton(btn_f, btn_text, close, color, w=200, h=42).pack()


# ═══════════════════════════════════════════════════════════════
#  MAIN APPLICATION
# ═══════════════════════════════════════════════════════════════
class BusApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gujarat Bus Booking System — Neon Edition")
        self.root.geometry("1160x740")
        self.root.configure(bg=BG)
        self.root.resizable(True, True)
        self.data = load_data()
        self._particle_cv = None
        self.show_home()

    def clear(self):
        if self._particle_cv:
            try: self._particle_cv.stop()
            except: pass
            self._particle_cv = None
        for w in self.root.winfo_children():
            w.destroy()

    # ─────────────────────────────────────────────────────────────
    #  HOME
    # ─────────────────────────────────────────────────────────────
    def show_home(self):
        self.clear()

        # animated particle banner
        pcv = ParticleCanvas(self.root, h=220)
        pcv.pack(fill="x")
        self._particle_cv = pcv
        self.root.after(100, pcv.start)

        # stats row
        self.root.update_idletasks()
        buses   = len(self.data["buses"])
        bkings  = len([b for b in self.data["bookings"] if b["status"]=="Confirmed"])
        revenue = sum(b["total"] for b in self.data["bookings"] if b["status"]=="Confirmed")

        stats_row = tk.Frame(self.root, bg=PANEL, pady=12)
        stats_row.pack(fill="x")
        inner_s = tk.Frame(stats_row, bg=PANEL)
        inner_s.pack()

        for lbl, val, col, icon in [
            ("TOTAL BUSES",      buses,          NEON_C, ">>"),
            ("ACTIVE BOOKINGS",  bkings,         NEON_G, "##"),
            ("TOTAL REVENUE",    f"Rs.{revenue:,}", NEON_O, "$$"),
        ]:
            sc = StatCard(inner_s, lbl, val, col, icon)
            sc.pack(side="left", padx=14)

        # divider
        tk.Frame(self.root, bg=NEON_C, height=1).pack(fill="x",
                                                      padx=0, pady=(8,4))

        # portal label
        tk.Label(self.root, text="[ SELECT YOUR PORTAL ]",
                bg=BG, fg=MUTED,
                font=("Courier New", 11)).pack(pady=(10, 14))

        # menu card row
        cards_row = tk.Frame(self.root, bg=BG)
        cards_row.pack()

        menus = [
            (">> ADMIN <<",     "Manage buses\n& bookings",  NEON_P, self.show_admin_login),
            (">> PASSENGER <<", "Book & manage\ntickets",    NEON_G, self.show_passenger_menu),
            (">> GRAPHS <<",    "Analytics &\nreports",      NEON_O, self.show_graphs_menu),
            (">> EXIT <<",      "Quit the\napplication",     NEON_R, self.root.destroy),
        ]
        for title, sub, col, cmd in menus:
            self._menu_card(cards_row, title, sub, col, cmd)


    def _menu_card(self, parent, title, sub, color, cmd):
        cv = tk.Canvas(parent, width=210, height=175,
                      bg=PANEL, highlightthickness=0, cursor="hand2")
        cv.pack(side="left", padx=10)

        def draw(hover=False):
            cv.delete("all")
            W, H = 210, 175
            bg_col = color if hover else PANEL

            # bg
            for i in range(H):
                t = i/H
                dim = 0.12 if not hover else 0.22
                r2,g2,b2 = [int(v) for v in
                    [int(c,16)*dim for c in
                     [color[1:3], color[3:5], color[5:7]]]]
                cv.create_line(0,i,W,i, fill=f"#{r2:02x}{g2:02x}{b2:02x}")

            # outer border glow
            for off, stip in [(1,""),(3,"gray25"),(5,"gray12")]:
                cv.create_rectangle(off,off,W-off,H-off,
                                   fill="", outline=color, width=1,
                                   stipple=stip if stip else "")

            # inner solid border
            cv.create_rectangle(2,2,W-2,H-2, fill="", outline=color, width=2)

            # corner details
            sz = 16
            for cx2,dx2 in [(4,1),(W-4,-1)]:
                cv.create_line(cx2,4,cx2+dx2*sz,4, fill=color, width=2)
                cv.create_line(cx2,4,cx2,4+sz,     fill=color, width=2)
                cv.create_line(cx2,H-4,cx2+dx2*sz,H-4, fill=color, width=2)
                cv.create_line(cx2,H-4,cx2,H-4-sz,     fill=color, width=2)

            # diagonal stripe at bottom
            for i in range(0, W+H, 20):
                cv.create_line(max(0,i-H),min(H,i),
                               min(W,i),max(0,i-W),
                               fill=color, width=1, stipple="gray12")

            # bottom color bar
            cv.create_rectangle(2,H-8,W-2,H-2, fill=color, outline="")

            # title text
            cv.create_text(W//2, 70, text=title,
                          font=("Courier New",11,"bold"),
                          fill=WHITE if hover else color)
            # sub text
            cv.create_text(W//2, 110, text=sub,
                          font=("Courier New",9), fill=MUTED,
                          justify="center")
            # hover caret
            if hover:
                cv.create_text(W//2, 145, text="[ ENTER ]",
                              font=("Courier New",9,"bold"), fill=color)

        draw(False)
        cv.bind("<Enter>",    lambda e: draw(True))
        cv.bind("<Leave>",    lambda e: draw(False))
        cv.bind("<Button-1>", lambda e: (draw(False), self.root.after(100, cmd)))

    # ─────────────────────────────────────────────────────────────
    #  ADMIN LOGIN  (with Change Password + Forgot Password)
    # ─────────────────────────────────────────────────────────────
    def show_admin_login(self):
        self.clear()
        section_header(self.root, "[ ADMIN SECURE LOGIN ]", NEON_P)

        outer = tk.Frame(self.root, bg=BG)
        outer.pack(expand=True, fill="both")

        # centred card
        card = tk.Frame(outer, bg=CARD, padx=0, pady=0,
                       highlightthickness=2, highlightbackground=NEON_P)
        card.place(relx=0.5, rely=0.45, anchor="center")

        # neon top strip
        tk.Frame(card, bg=NEON_P, height=3).pack(fill="x")

        inner = tk.Frame(card, bg=CARD, padx=40, pady=30)
        inner.pack()

        tk.Label(inner, text=">> AUTHENTICATION REQUIRED <<",
                bg=CARD, fg=NEON_P,
                font=("Courier New",12,"bold")).grid(
                row=0, columnspan=2, pady=(0,20))

        pwd_var = neon_entry(inner, "PASSWORD :", 1, show="*", width=22, color=NEON_P)

        def verify():
            if pwd_var.get() == ADMIN_PASSWORD_STORE["value"]:
                self.show_admin_menu()
            else:
                messagebox.showerror("ACCESS DENIED", "[ERROR] Wrong Password!")

        bf = tk.Frame(inner, bg=CARD); bf.grid(row=2, columnspan=2, pady=18)
        NeonButton(bf, "[ AUTHENTICATE ]", verify, NEON_P, w=180, h=40).pack(side="left", padx=6)
        NeonButton(bf, "[ BACK ]", self.show_home, NEON_C, w=110, h=40).pack(side="left", padx=6)

        # ── Forgot Password link ──────────────────────────────────
        forgot_lbl = tk.Label(inner, text="[ FORGOT PASSWORD? ]",
                              bg=CARD, fg=NEON_Y,
                              font=("Courier New", 9, "underline"),
                              cursor="hand2")
        forgot_lbl.grid(row=3, columnspan=2, pady=(0, 4))
        forgot_lbl.bind("<Button-1>", lambda e: self._show_forgot_password())

        self.root.bind("<Return>", lambda e: verify())

        # matrix-style decoration
        deco = tk.Label(outer,
            text="\n".join(["".join([random.choice("01") for _ in range(40)]) for _ in range(8)]),
            bg=BG, fg="#001A00", font=("Courier New",9))
        deco.place(relx=0.05, rely=0.3)
        deco2 = tk.Label(outer,
            text="\n".join(["".join([random.choice("01") for _ in range(40)]) for _ in range(8)]),
            bg=BG, fg="#001A00", font=("Courier New",9))
        deco2.place(relx=0.75, rely=0.3)

    # ─────────────────────────────────────────────────────────────
    #  FORGOT PASSWORD POPUP
    # ─────────────────────────────────────────────────────────────
    def _show_forgot_password(self):
        pop = tk.Toplevel(self.root)
        pop.title("[ FORGOT PASSWORD ]")
        pop.configure(bg=DEEP)
        pop.geometry("480x400")
        pop.grab_set()
        pop.resizable(False, False)

        tk.Canvas(pop, height=6, bg=NEON_Y, highlightthickness=0).pack(fill="x")
        tk.Label(pop, text="[ FORGOT PASSWORD — RECOVERY ]",
                 bg=DEEP, fg=NEON_Y,
                 font=("Courier New", 13, "bold")).pack(pady=(16, 4))

        sep = tk.Canvas(pop, height=2, bg=DEEP, highlightthickness=0)
        sep.pack(fill="x", padx=20, pady=(0, 10))
        sep.update_idletasks()
        sep.create_line(0, 1, sep.winfo_width() or 440, 1, fill=NEON_Y, width=2)

        body = tk.Frame(pop, bg=CARD,
                        highlightthickness=1, highlightbackground=NEON_Y)
        body.pack(padx=20, pady=6, fill="both", expand=True)
        tk.Frame(body, bg=NEON_Y, height=2).pack(fill="x")

        form = tk.Frame(body, bg=CARD, padx=20, pady=16)
        form.pack(fill="both", expand=True)

        # Security question
        tk.Label(form,
                 text="SECURITY QUESTION :",
                 bg=CARD, fg=MUTED,
                 font=("Courier New", 9)).grid(row=0, columnspan=2, sticky="w", pady=(0, 2))
        tk.Label(form,
                 text='"What is the name of the state this system serves?"',
                 bg=CARD, fg=NEON_Y,
                 font=("Courier New", 10, "italic"),
                 wraplength=380).grid(row=1, columnspan=2, sticky="w", pady=(0, 12))

        ans_var  = neon_entry(form, "YOUR ANSWER :",  2, width=20, color=NEON_Y)
        new_var  = neon_entry(form, "NEW PASSWORD :", 3, show="*", width=20, color=NEON_Y)
        conf_var = neon_entry(form, "CONFIRM PWD :",  4, show="*", width=20, color=NEON_Y)

        def do_reset():
            ans  = ans_var.get().strip().lower()
            newp = new_var.get().strip()
            conf = conf_var.get().strip()

            if ans != SECRET_ANSWER.lower():
                messagebox.showerror("WRONG ANSWER",
                                     "[ERROR] Security answer is incorrect!", parent=pop)
                return
            if not newp:
                messagebox.showwarning("MISSING", "Enter a new password!", parent=pop)
                return
            if len(newp) < 6:
                messagebox.showwarning("TOO SHORT",
                                       "Password must be at least 6 characters!", parent=pop)
                return
            if newp != conf:
                messagebox.showerror("MISMATCH",
                                     "[ERROR] Passwords do not match!", parent=pop)
                return

            ADMIN_PASSWORD_STORE["value"] = newp
            save_admin_password(newp)
            messagebox.showinfo("SUCCESS",
                                "Password has been reset successfully!\n"
                                "Please login with your new password.", parent=pop)
            pop.destroy()

        btn_row = tk.Frame(form, bg=CARD)
        btn_row.grid(row=5, columnspan=2, pady=16)
        NeonButton(btn_row, "[ RESET PASSWORD ]", do_reset, NEON_Y, w=200, h=40).pack(side="left", padx=6)
        NeonButton(btn_row, "[ CANCEL ]", pop.destroy, NEON_C, w=110, h=40).pack(side="left", padx=6)

    # ─────────────────────────────────────────────────────────────
    #  ADMIN MENU  (with Change Password option)
    # ─────────────────────────────────────────────────────────────
    def show_admin_menu(self):
        self.root.unbind("<Return>")
        self.clear()
        section_header(self.root, "[ ADMIN CONTROL CENTER ]", NEON_P)

        mf = tk.Frame(self.root, bg=BG, pady=20)
        mf.pack(expand=True)

        tk.Label(mf, text="SELECT OPERATION", bg=BG, fg=MUTED,
                font=("Courier New",10)).pack(pady=(0,16))

        items = [
            ("[ VIEW ALL BUSES ]",      self.adm_view_buses,      NEON_C),
            ("[ VIEW ALL BOOKINGS ]",   self.adm_view_bookings,   NEON_P),
            ("[ ADD NEW BUS ]",         self.adm_add_bus,         NEON_G),
            ("[ REMOVE BUS ]",          self.adm_cancel_bus,      NEON_R),
            ("[ BACK TO HOME ]",        self.show_home,           MUTED),
        ]
        for text, cmd, col in items:
            NeonButton(mf, text, cmd, col, w=280, h=44).pack(pady=7)

    # ─────────────────────────────────────────────────────────────
    #  CHANGE PASSWORD POPUP  (accessible from Admin Menu)
    # ─────────────────────────────────────────────────────────────
    def _show_change_password(self):
        pop = tk.Toplevel(self.root)
        pop.title("[ CHANGE ADMIN PASSWORD ]")
        pop.configure(bg=DEEP)
        pop.geometry("460x360")
        pop.grab_set()
        pop.resizable(False, False)

        tk.Canvas(pop, height=6, bg=NEON_Y, highlightthickness=0).pack(fill="x")
        tk.Label(pop, text="[ CHANGE ADMIN PASSWORD ]",
                 bg=DEEP, fg=NEON_Y,
                 font=("Courier New", 13, "bold")).pack(pady=(16, 4))

        sep = tk.Canvas(pop, height=2, bg=DEEP, highlightthickness=0)
        sep.pack(fill="x", padx=20, pady=(0, 10))
        sep.update_idletasks()
        sep.create_line(0, 1, sep.winfo_width() or 420, 1, fill=NEON_Y, width=2)

        body = tk.Frame(pop, bg=CARD,
                        highlightthickness=1, highlightbackground=NEON_Y)
        body.pack(padx=20, pady=6, fill="both", expand=True)
        tk.Frame(body, bg=NEON_Y, height=2).pack(fill="x")

        form = tk.Frame(body, bg=CARD, padx=20, pady=20)
        form.pack(fill="both", expand=True)

        cur_var  = neon_entry(form, "CURRENT PWD :", 0, show="*", width=22, color=NEON_Y)
        new_var  = neon_entry(form, "NEW PASSWORD :", 1, show="*", width=22, color=NEON_Y)
        conf_var = neon_entry(form, "CONFIRM PWD :",  2, show="*", width=22, color=NEON_Y)

        def do_change():
            cur  = cur_var.get().strip()
            newp = new_var.get().strip()
            conf = conf_var.get().strip()

            if cur != ADMIN_PASSWORD_STORE["value"]:
                messagebox.showerror("WRONG PASSWORD",
                                     "[ERROR] Current password is incorrect!", parent=pop)
                return
            if not newp:
                messagebox.showwarning("MISSING", "Enter a new password!", parent=pop)
                return
            if len(newp) < 6:
                messagebox.showwarning("TOO SHORT",
                                       "Password must be at least 6 characters!", parent=pop)
                return
            if newp != conf:
                messagebox.showerror("MISMATCH",
                                     "[ERROR] New passwords do not match!", parent=pop)
                return
            if newp == cur:
                messagebox.showwarning("SAME PASSWORD",
                                       "New password is same as current!", parent=pop)
                return

            ADMIN_PASSWORD_STORE["value"] = newp
            save_admin_password(newp)
            messagebox.showinfo("SUCCESS",
                                "Password changed successfully!", parent=pop)
            pop.destroy()

        btn_row = tk.Frame(form, bg=CARD)
        btn_row.grid(row=3, columnspan=2, pady=16)
        NeonButton(btn_row, "[ SAVE PASSWORD ]", do_change, NEON_Y, w=190, h=40).pack(side="left", padx=6)
        NeonButton(btn_row, "[ CANCEL ]", pop.destroy, NEON_C, w=110, h=40).pack(side="left", padx=6)

    def adm_view_buses(self):
        self.clear()
        section_header(self.root, "[ ALL REGISTERED BUSES ]", NEON_C)
        cols  = ["Bus ID","Route","Total","Available","Type","Price (Rs.)"]
        wids  = [85,290,80,100,80,100]
        rows  = [(b["id"],b["route"],b["seats"],b["available"],
                  b["type"],f'Rs.{b["price"]}') for b in self.data["buses"]]
        neon_table(self.root, cols, rows, wids, NEON_C)
        NeonButton(self.root,"[ BACK ]",self.show_admin_menu,NEON_C,w=160,h=38).pack(pady=10)

    def adm_view_bookings(self):
        self.clear()
        section_header(self.root, "[ ALL BOOKINGS DATABASE ]", NEON_P)
        cols=["Booking ID","Passenger","Bus ID","Seats","Date","Payment","Total","Status"]
        wids=[90,145,75,55,100,75,80,90]
        rows=[(b["booking_id"],b["name"],b["bus_id"],b["seats"],
               b["date"],b["payment"],f'Rs.{b["total"]}',b["status"])
              for b in self.data["bookings"]]
        neon_table(self.root, cols, rows, wids, NEON_P)
        NeonButton(self.root,"[ BACK ]",self.show_admin_menu,NEON_P,w=160,h=38).pack(pady=10)

    def adm_add_bus(self):
        self.clear()
        section_header(self.root, "[ ADD NEW BUS TO FLEET ]", NEON_G)

        outer = tk.Frame(self.root, bg=BG); outer.pack(expand=True, fill="both")
        card  = tk.Frame(outer, bg=CARD, padx=0, pady=0,
                        highlightthickness=2, highlightbackground=NEON_G)
        card.place(relx=0.5, rely=0.5, anchor="center")
        tk.Frame(card, bg=NEON_G, height=3).pack(fill="x")
        inner = tk.Frame(card, bg=CARD, padx=30, pady=24); inner.pack()

        tk.Label(inner, text=">> ENTER BUS SPECIFICATIONS <<",
                bg=CARD, fg=NEON_G,
                font=("Courier New",11,"bold")).grid(row=0,columnspan=2,pady=(0,14))

        bus_id_v = neon_entry(inner,"BUS ID :",    1,width=22,color=NEON_G)
        route_v  = neon_entry(inner,"ROUTE :",     2,width=32,color=NEON_G)
        seats_v  = neon_entry(inner,"TOTAL SEATS:",3,width=22,color=NEON_G)
        price_v  = neon_entry(inner,"PRICE (Rs.):",4,width=22,color=NEON_G)

        tk.Label(inner,text="BUS TYPE :",bg=CARD,fg=MUTED,
                font=("Courier New",10)).grid(row=5,column=0,sticky="w",padx=(18,8),pady=8)
        type_var=tk.StringVar(value="AC")
        tf=tk.Frame(inner,bg=CARD); tf.grid(row=5,column=1,sticky="w",pady=8)
        for t,tc in [("AC",NEON_C),("Non-AC",NEON_O)]:
            tk.Radiobutton(tf,text=t,variable=type_var,value=t,
                          bg=CARD,fg=tc,selectcolor="#001122",
                          activebackground=CARD,
                          font=("Courier New",11,"bold"),
                          indicatoron=True).pack(side="left",padx=14)

        def add():
            if not all([bus_id_v.get(),route_v.get(),seats_v.get(),price_v.get()]):
                messagebox.showwarning("MISSING","Fill all fields!"); return
            try: s,p=int(seats_v.get()),int(price_v.get())
            except: messagebox.showerror("ERROR","Seats & Price must be numbers!"); return
            if any(b["id"]==bus_id_v.get() for b in self.data["buses"]):
                messagebox.showerror("ERROR","Bus ID already exists!"); return
            raw_route = route_v.get().strip()
            if " to " in raw_route.lower():
                parts = raw_route.lower().split(" to ", 1)
                city_a = parts[0].strip()
                city_b = parts[1].strip()
                if city_a == city_b:
                    messagebox.showerror("INVALID ROUTE",
                        f"[ERROR] Source and Destination cannot be the same city!\n\n"
                        f"You entered: '{raw_route}'\n"
                        "Please enter a valid route like: Rajkot to Jamnagar")
                    return
            else:
                messagebox.showerror("INVALID ROUTE FORMAT",
                    "Route must be in format:\n  CityA to CityB\n\nExample: Rajkot to Jamnagar")
                return
            self.data["buses"].append({"id":bus_id_v.get(),"route":route_v.get(),
                "seats":s,"available":s,"type":type_var.get(),"price":p})
            save_data(self.data)
            messagebox.showinfo(
                "BUS ADDED SUCCESSFULLY",
                f"Bus Added Successfully!\n\n"
                f"Bus ID  :  {bus_id_v.get()}\n"
                f"Route   :  {route_v.get()}\n"
                f"Seats   :  {s}\n"
                f"Type    :  {type_var.get()}\n"
                f"Price   :  Rs.{p}"
            )
            self.show_admin_menu()

        bf=tk.Frame(inner,bg=CARD); bf.grid(row=6,columnspan=2,pady=18)
        NeonButton(bf,"[ ADD BUS ]",add,NEON_G,w=170,h=40).pack(side="left",padx=6)
        NeonButton(bf,"[ BACK ]",self.show_admin_menu,NEON_C,w=110,h=40).pack(side="left",padx=6)

    def adm_cancel_bus(self):
        self.clear()
        section_header(self.root, "[ REMOVE BUS FROM FLEET ]", NEON_R)

        top = tk.Frame(self.root, bg=CARD,
                      highlightthickness=1, highlightbackground=NEON_R)
        top.pack(fill="x", padx=12, pady=10)
        tk.Frame(top, bg=NEON_R, height=2).pack(fill="x")
        inner = tk.Frame(top, bg=CARD, pady=16); inner.pack()
        bid_v = neon_entry(inner,"BUS ID TO REMOVE :",0,width=18,color=NEON_R)

        def remove():
            bid=bid_v.get().strip()
            bus=next((b for b in self.data["buses"] if b["id"]==bid),None)
            if not bus: messagebox.showerror("ERROR","Bus ID not found!"); return
            if messagebox.askyesno("CONFIRM",f"Remove bus {bid} ({bus['route']})?"):
                self.data["buses"]=[b for b in self.data["buses"] if b["id"]!=bid]
                save_data(self.data)
                messagebox.showinfo("REMOVED",f"Bus {bid} removed from fleet.")
                self.adm_cancel_bus()

        bf=tk.Frame(inner,bg=CARD); bf.grid(row=1,columnspan=2,pady=12)
        NeonButton(bf,"[ REMOVE BUS ]",remove,NEON_R,w=180,h=40).pack(side="left",padx=6)
        NeonButton(bf,"[ BACK ]",self.show_admin_menu,NEON_C,w=110,h=40).pack(side="left",padx=6)

        tk.Label(self.root,text="  CURRENT FLEET :",bg=BG,fg=MUTED,
                font=("Courier New",10)).pack(anchor="w",padx=16,pady=(4,0))
        rows=[(b["id"],b["route"],b["type"],b["available"]) for b in self.data["buses"]]
        neon_table(self.root,["Bus ID","Route","Type","Available Seats"],rows,
                  [90,310,80,130],NEON_R)

    # ─────────────────────────────────────────────────────────────
    #  PASSENGER MENU
    # ─────────────────────────────────────────────────────────────
    def show_passenger_menu(self):
        self.clear()
        section_header(self.root, "[ PASSENGER PORTAL ]", NEON_G)
        mf = tk.Frame(self.root, bg=BG, pady=20); mf.pack(expand=True)
        tk.Label(mf,text="SELECT SERVICE",bg=BG,fg=MUTED,
                font=("Courier New",10)).pack(pady=(0,16))
        for text,cmd,col in [
            ("[ VIEW AVAILABLE BUSES ]", self.pax_view_buses,   NEON_C),
            ("[ BOOK A TICKET ]",        self.pax_book_ticket,  NEON_G),
            ("[ CANCEL MY TICKET ]",     self.pax_cancel_ticket,NEON_R),
            ("[ BACK TO HOME ]",         self.show_home,        MUTED),
        ]:
            NeonButton(mf,text,cmd,col,w=280,h=44).pack(pady=7)

    def pax_view_buses(self):
        self.clear()
        section_header(self.root, "[ AVAILABLE BUSES ]", NEON_C)
        cols=["Bus ID","Route","Available Seats","Type","Price (Rs.)"]
        wids=[85,310,130,80,100]
        rows=[(b["id"],b["route"],b["available"],b["type"],f'Rs.{b["price"]}')
              for b in self.data["buses"] if b["available"]>0]
        neon_table(self.root,cols,rows,wids,NEON_C)
        NeonButton(self.root,"[ BACK ]",self.show_passenger_menu,NEON_C,w=160,h=38).pack(pady=10)

    # ─────────────────────────────────────────────────────────────
    #  BOOK TICKET
    # ─────────────────────────────────────────────────────────────
    def pax_book_ticket(self):
        self.clear()
        section_header(self.root, "[ BOOK YOUR TICKET ]", NEON_G)

        main = tk.Frame(self.root, bg=BG)
        main.pack(fill="both", expand=True, padx=10, pady=8)

        # ── LEFT: form ────────────────────────────────────────────────
        left_wrap = tk.Frame(main, bg=NEON_G, padx=1, pady=1)
        left_wrap.pack(side="left", fill="y", padx=(2,5))
        left = tk.Frame(left_wrap, bg=CARD)
        left.pack(fill="both", expand=True)
        tk.Frame(left, bg=NEON_G, height=3).pack(fill="x")

        tk.Label(left, text="  >> BOOKING FORM <<", bg=CARD, fg=NEON_G,
                font=("Courier New",12,"bold")).pack(pady=(12,6), anchor="w")
        tk.Frame(left, bg=BORDER, height=1).pack(fill="x", padx=10)

        form = tk.Frame(left, bg=CARD); form.pack(padx=8, pady=6, fill="x")

        name_var  = neon_entry(form,"PASSENGER NAME :", 0, width=24, color=NEON_G)
        busid_var = neon_entry(form,"BUS ID :",          1, width=24, color=NEON_G)
        seats_var = neon_entry(form,"NO. OF SEATS :",    2, width=24, color=NEON_G)

        # ── DATE FIELD WITH CALENDAR PICKER ──────────────────────────
        tk.Label(form, text="TRAVEL DATE :", bg=CARD, fg=MUTED,
                 font=("Courier New", 10)).grid(row=3, column=0, sticky="w", padx=(18,8), pady=8)
        date_var = tk.StringVar()
        date_row = tk.Frame(form, bg=CARD)
        date_row.grid(row=3, column=1, sticky="w", pady=8)

        date_frm = tk.Frame(date_row, bg=NEON_G, padx=1, pady=1)
        date_frm.pack(side="left")
        date_ent = tk.Entry(date_frm, textvariable=date_var, bg="#080F1E", fg=NEON_G,
                            font=("Courier New", 11), relief="flat", bd=0,
                            insertbackground=NEON_G, width=14,
                            highlightthickness=0, state="readonly")
        date_ent.pack(ipady=7, ipadx=6)

        def open_calendar():
            cal_win = tk.Toplevel(self.root)
            cal_win.title("Select Date")
            cal_win.configure(bg=DEEP)
            cal_win.resizable(False, False)
            cal_win.grab_set()

            tk.Label(cal_win, text="[ SELECT TRAVEL DATE ]", bg=DEEP, fg=NEON_G,
                     font=("Courier New", 11, "bold")).pack(pady=(10, 4))

            today = __import__("datetime").date.today()
            cur_year  = today.year
            cur_month = today.month
            cur_day   = today.day

            state = {"year": cur_year, "month": cur_month}

            MONTHS = ["January","February","March","April","May","June",
                      "July","August","September","October","November","December"]

            nav = tk.Frame(cal_win, bg=DEEP); nav.pack(fill="x", padx=10, pady=(4,0))

            month_lbl = tk.Label(nav, text="", bg=DEEP, fg=NEON_C,
                                 font=("Courier New", 11, "bold"), width=18)
            month_lbl.pack(side="left", expand=True)

            grid_frame = tk.Frame(cal_win, bg=DEEP)
            grid_frame.pack(padx=10, pady=6)

            import calendar as _cal
            import datetime as _dt

            prev_btn_ref = [None]
            next_btn_ref = [None]

            def render_calendar():
                for w in grid_frame.winfo_children():
                    w.destroy()
                y, m = state["year"], state["month"]
                month_lbl.config(text=f"{MONTHS[m-1]}  {y}")
                # disable prev button if already on current month/year
                is_current_month = (y == cur_year and m == cur_month)
                if prev_btn_ref[0]:
                    prev_btn_ref[0].config(
                        state="disabled" if is_current_month else "normal",
                        fg=MUTED if is_current_month else NEON_C,
                        cursor="arrow" if is_current_month else "hand2"
                    )
                days_hdr = ["Mo","Tu","We","Th","Fr","Sa","Su"]
                for col, d in enumerate(days_hdr):
                    tk.Label(grid_frame, text=d, bg=DEEP, fg=MUTED,
                             font=("Courier New", 9, "bold"), width=4).grid(row=0, column=col, padx=2, pady=2)
                cal_obj = _cal.monthcalendar(y, m)
                for r, week in enumerate(cal_obj):
                    for col, day in enumerate(week):
                        if day == 0:
                            tk.Label(grid_frame, text="", bg=DEEP, width=4).grid(row=r+1, column=col)
                        else:
                            # past date check
                            this_date = _dt.date(y, m, day)
                            is_past   = this_date < today
                            is_today  = (this_date == today)
                            if is_past:
                                # greyed out, not clickable
                                tk.Label(grid_frame, text=str(day),
                                         bg=DEEP, fg="#2A3A4A",
                                         font=("Courier New", 10), width=4).grid(row=r+1, column=col, padx=2, pady=2)
                            else:
                                fg_col = NEON_Y if is_today else WHITE
                                btn = tk.Button(grid_frame, text=str(day),
                                                bg=GLOW_G if is_today else CARD,
                                                fg=fg_col,
                                                font=("Courier New", 10, "bold" if is_today else "normal"),
                                                relief="flat", bd=0, width=4, cursor="hand2",
                                                activebackground=NEON_G, activeforeground=BG,
                                                command=lambda d=day: pick_day(d))
                                btn.grid(row=r+1, column=col, padx=2, pady=2)

            def pick_day(day):
                y, m = state["year"], state["month"]
                date_var.set(f"{y:04d}-{m:02d}-{day:02d}")
                cal_win.destroy()

            def prev_month():
                # block going before current month
                if state["year"] == cur_year and state["month"] == cur_month:
                    return
                if state["month"] == 1:
                    state["month"] = 12; state["year"] -= 1
                else:
                    state["month"] -= 1
                render_calendar()

            def next_month():
                if state["month"] == 12:
                    state["month"] = 1; state["year"] += 1
                else:
                    state["month"] += 1
                render_calendar()

            pb = tk.Button(nav, text="<", bg=CARD, fg=NEON_C, font=("Courier New",11,"bold"),
                      relief="flat", bd=0, cursor="hand2",
                      command=prev_month)
            pb.pack(side="left", padx=4)
            prev_btn_ref[0] = pb

            nb = tk.Button(nav, text=">", bg=CARD, fg=NEON_C, font=("Courier New",11,"bold"),
                      relief="flat", bd=0, cursor="hand2",
                      command=next_month)
            nb.pack(side="right", padx=4)
            next_btn_ref[0] = nb

            render_calendar()

            tk.Button(cal_win, text="[ CANCEL ]", bg=CARD, fg=NEON_R,
                      font=("Courier New", 9), relief="flat", bd=0, cursor="hand2",
                      command=cal_win.destroy).pack(pady=(0,8))

        cal_btn = tk.Button(date_row, text="📅", bg=CARD, fg=NEON_G,
                            font=("Courier New", 13), relief="flat", bd=0,
                            cursor="hand2", activebackground=GLOW_G,
                            command=open_calendar)
        cal_btn.pack(side="left", padx=(6, 0))

        # payment
        tk.Label(form,text="PAYMENT MODE :",bg=CARD,fg=MUTED,
                font=("Courier New",10)).grid(row=4,column=0,sticky="w",padx=(18,8),pady=8)
        pay_var=tk.StringVar(value="Online")
        pf=tk.Frame(form,bg=CARD); pf.grid(row=4,column=1,sticky="w",pady=8)
        for p,pc in [("Cash",NEON_O),("Online",NEON_C)]:
            tk.Radiobutton(pf,text=p,variable=pay_var,value=p,
                          bg=CARD,fg=pc,selectcolor="#001122",
                          activebackground=CARD,
                          font=("Courier New",11,"bold")).pack(side="left",padx=10)

        # live price
        price_cv = tk.Canvas(form, height=40, bg=CARD, highlightthickness=0)
        price_cv.grid(row=5, columnspan=2, pady=4, sticky="ew")

        def update_price(*a):
            price_cv.delete("all")
            try:
                s   = int(seats_var.get())
                bus = next((b for b in self.data["buses"]
                            if b["id"]==busid_var.get().strip().upper()),None)
                if bus:
                    total = bus["price"]*s
                    W = price_cv.winfo_width() or 300
                    price_cv.create_rectangle(0,4,W,36,fill=GLOW_G,outline="")
                    price_cv.create_text(W//2, 20,
                        text=f"ESTIMATED TOTAL :  Rs. {total:,}",
                        font=("Courier New",11,"bold"), fill=NEON_G)
            except: pass

        seats_var.trace_add("write", update_price)
        busid_var.trace_add("write", update_price)

        def confirm_booking():
            n  = name_var.get().strip()
            bi = busid_var.get().strip().upper()
            st = seats_var.get().strip()
            dt = date_var.get().strip()
            pm = pay_var.get()

            if not n:
                messagebox.showwarning("MISSING","Enter Passenger Name!"); return
            if not bi:
                messagebox.showwarning("MISSING","Enter Bus ID!"); return
            if not st:
                messagebox.showwarning("MISSING","Enter number of Seats!"); return
            if not dt:
                messagebox.showwarning("MISSING","Enter travel Date!"); return
            try: s=int(st)
            except: messagebox.showerror("ERROR","Seats must be a number!"); return
            if s<=0: messagebox.showerror("ERROR","Seats must be > 0!"); return

            bus=next((b for b in self.data["buses"] if b["id"]==bi),None)
            if not bus:
                messagebox.showerror("NOT FOUND",
                    f"Bus '{bi}' not found!\nSelect from the table on the right."); return
            if bus["available"]<s:
                messagebox.showerror("NO SEATS",
                    f"Only {bus['available']} seat(s) left in {bi}!"); return

            total=bus["price"]*s
            bus["available"]-=s
            new_id=f"BK{self.data['booking_counter']:03d}"
            self.data["booking_counter"]+=1
            self.data["bookings"].append({
                "booking_id":new_id,"name":n,"bus_id":bi,
                "seats":s,"date":dt,"payment":pm,
                "total":total,"status":"Confirmed"
            })
            save_data(self.data)

            show_receipt_popup(
                self.root, "[ BOOKING CONFIRMED ]",
                [("Booking ID",  new_id,         NEON_Y),
                 ("Passenger",   n,              WHITE),
                 ("Bus ID",      bi,             NEON_C),
                 ("Route",       bus["route"],   MUTED),
                 ("Seats",       str(s),         WHITE),
                 ("Date",        dt,             WHITE),
                 ("Payment",     pm,             NEON_O if pm=="Cash" else NEON_C),
                 ("",            "="*30,         BORDER),
                 ("TOTAL PRICE", f"Rs. {total:,}", NEON_G)],
                NEON_G, "[ DONE ]", self.pax_book_ticket)

        bf=tk.Frame(left,bg=CARD); bf.pack(pady=12,padx=10)
        NeonButton(bf,"[ CONFIRM BOOKING ]",confirm_booking,NEON_G,w=200,h=42).pack(side="left",padx=6)
        NeonButton(bf,"[ BACK ]",self.show_passenger_menu,NEON_C,w=100,h=42).pack(side="left",padx=6)

        # ── RIGHT: bus list ───────────────────────────────────────────
        right = tk.Frame(main, bg=BG)
        right.pack(side="left", fill="both", expand=True, padx=(5,2))

        tk.Label(right,
                text="  AVAILABLE BUSES  (click row -> auto-fill Bus ID)",
                bg=BG, fg=MUTED, font=("Courier New",9)).pack(anchor="w", pady=(4,2))

        avail = [b for b in self.data["buses"] if b["available"]>0]
        cols  = ["Bus ID","Route","Available","Type","Price"]
        wids  = [80,250,90,75,80]
        rows  = [(b["id"],b["route"],b["available"],b["type"],f'Rs.{b["price"]}')
                 for b in avail]
        tree  = neon_table(right, cols, rows, wids, NEON_G)

        def row_click(e):
            sel=tree.selection()
            if sel:
                vals=tree.item(sel[0],"values")
                busid_var.set(vals[0])
                update_price()
        tree.bind("<<TreeviewSelect>>",row_click)

    # ─────────────────────────────────────────────────────────────
    #  CANCEL TICKET
    # ─────────────────────────────────────────────────────────────
    def pax_cancel_ticket(self):
        self.clear()
        section_header(self.root, "[ CANCEL YOUR TICKET ]", NEON_R)

        top_wrap = tk.Frame(self.root, bg=NEON_R, padx=1, pady=1)
        top_wrap.pack(fill="x", padx=12, pady=(10,4))
        top = tk.Frame(top_wrap, bg=CARD, pady=16); top.pack(fill="x")
        tk.Frame(top, bg=NEON_R, height=2).pack(fill="x")

        form_wrap=tk.Frame(top,bg=CARD); form_wrap.pack(pady=6)

        tk.Label(form_wrap,text=">> ENTER BOOKING ID TO CANCEL <<",
                bg=CARD,fg=NEON_R,
                font=("Courier New",11,"bold")).grid(row=0,columnspan=2,pady=(8,10))

        bid_var=neon_entry(form_wrap,"BOOKING ID :",1,width=20,color=NEON_R)

        def do_cancel():
            bid=bid_var.get().strip().upper()
            if not bid:
                messagebox.showwarning("MISSING","Enter Booking ID!"); return

            bk=next((b for b in self.data["bookings"]
                     if b["booking_id"]==bid and b["status"]=="Confirmed"),None)
            if bk is None:
                exists=next((b for b in self.data["bookings"]
                             if b["booking_id"]==bid),None)
                if exists:
                    messagebox.showerror("ALREADY CANCELLED",
                        f"Booking {bid} is already cancelled!")
                else:
                    messagebox.showerror("NOT FOUND",
                        f"Booking '{bid}' not found!\n"
                        "Select from the confirmed bookings below.")
                return

            if not messagebox.askyesno("CONFIRM CANCELLATION",
                f"Cancel booking {bk['booking_id']} for {bk['name']}?\n"
                f"Bus: {bk['bus_id']}  |  Seats: {bk['seats']}  |  Amount: Rs.{bk['total']:,}"):
                return

            bk["status"]="Cancelled"
            bus=next((b for b in self.data["buses"] if b["id"]==bk["bus_id"]),None)
            if bus: bus["available"]+=bk["seats"]
            save_data(self.data)

            show_receipt_popup(
                self.root, "[ TICKET CANCELLED ]",
                [("Booking ID",  bk["booking_id"], NEON_R),
                 ("Passenger",   bk["name"],       WHITE),
                 ("Bus ID",      bk["bus_id"],     NEON_C),
                 ("Seats",       str(bk["seats"]), WHITE),
                 ("Refund",      f"Rs. {bk['total']:,}", NEON_G),
                 ("",            "-"*30,            BORDER),
                 ("STATUS",      "Refund in 24 hours", NEON_Y)],
                NEON_R, "[ CLOSE ]", self.pax_cancel_ticket)

        bf=tk.Frame(form_wrap,bg=CARD); bf.grid(row=2,columnspan=2,pady=12)
        NeonButton(bf,"[ CANCEL TICKET ]",do_cancel,NEON_R,w=200,h=42).pack(side="left",padx=8)
        NeonButton(bf,"[ BACK ]",self.show_passenger_menu,NEON_C,w=110,h=42).pack(side="left",padx=8)

        tk.Label(self.root,text="  CONFIRMED BOOKINGS  (click to auto-fill Booking ID) :",
                bg=BG,fg=MUTED,font=("Courier New",9)).pack(anchor="w",padx=16,pady=(6,2))

        confirmed=[b for b in self.data["bookings"] if b["status"]=="Confirmed"]
        cols=["Booking ID","Passenger","Bus ID","Seats","Date","Payment","Total"]
        wids=[90,155,80,60,100,80,80]
        rows=[(b["booking_id"],b["name"],b["bus_id"],b["seats"],
               b["date"],b["payment"],f'Rs.{b["total"]}') for b in confirmed]
        tree=neon_table(self.root,cols,rows,wids,NEON_R)

        def row_sel(e):
            sel=tree.selection()
            if sel:
                vals=tree.item(sel[0],"values")
                bid_var.set(vals[0])
        tree.bind("<<TreeviewSelect>>",row_sel)

    # ─────────────────────────────────────────────────────────────
    #  GRAPHS MENU
    # ─────────────────────────────────────────────────────────────
    def show_graphs_menu(self):
        self.clear()
        section_header(self.root, "[ ANALYTICS DASHBOARD ]", NEON_O)
        mf=tk.Frame(self.root,bg=BG,pady=20); mf.pack(expand=True)
        tk.Label(mf,text="SELECT CHART",bg=BG,fg=MUTED,
                font=("Courier New",10)).pack(pady=(0,16))
        for text,cmd,col in [
            ("[ BAR CHART  -  AC vs Non-AC Buses ]", self.graph_bar, NEON_C),
            ("[ PIE CHART  -  Revenue Breakdown  ]", self.graph_pie, NEON_O),
            ("[ BACK TO HOME ]",                     self.show_home, MUTED),
        ]:
            NeonButton(mf,text,cmd,col,w=340,h=44).pack(pady=7)

    # ─────────────────────────────────────────────────────────────
    #  BAR CHART
    # ─────────────────────────────────────────────────────────────
    def graph_bar(self):
        self.clear()
        section_header(self.root,"[ BAR CHART : AC vs NON-AC FLEET ANALYSIS ]",NEON_C)

        ac    =[b for b in self.data["buses"] if b["type"]=="AC"]
        nonac =[b for b in self.data["buses"] if b["type"]=="Non-AC"]

        fr=tk.Frame(self.root,bg=BG); fr.pack(fill="both",expand=True,padx=8,pady=4)

        ac_count    = len(ac)
        nonac_count = len(nonac)

        fig=plt.figure(figsize=(7,5), facecolor="#050810")
        ax=fig.add_subplot(111); ax.set_facecolor("#050A14")

        cats   = [" AC ", " Non-AC "]
        values = [ac_count, nonac_count]
        colors = [NEON_C, NEON_O]

        bars = ax.bar(cats, values, color=colors, alpha=0.85,
                      width=0.45, edgecolor=BG, linewidth=0.8)
        # glow
        ax.bar(cats, values, color=colors, alpha=0.15, width=0.58)

        # value labels on top of each bar
        for bar, val, col in zip(bars, values, colors):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                    str(val), ha="center", va="bottom", color=col,
                    fontsize=20, fontweight="bold", fontfamily="monospace")

        ax.set_title("AC  vs  Non-AC  Buses",
                     color=NEON_C, fontsize=14, pad=14, fontfamily="monospace",
                     fontweight="bold")
        ax.set_ylabel("Number of Buses", color=MUTED, fontfamily="monospace", fontsize=10)
        ax.tick_params(colors=MUTED)
        ax.set_xticklabels(cats, color=WHITE, fontsize=13, fontweight="bold")
        ax.set_ylim(0, max(ac_count, nonac_count) + 2)
        for sp in ax.spines.values(): sp.set_color(BORDER)
        ax.yaxis.grid(True, color=BORDER, linestyle="--", alpha=0.5)
        ax.set_axisbelow(True)

        plt.tight_layout(pad=2)
        FigureCanvasTkAgg(fig,master=fr).get_tk_widget().pack(fill="both",expand=True)
        NeonButton(self.root,"[ BACK ]",self.show_graphs_menu,NEON_C,w=160,h=38).pack(pady=6)

    # ─────────────────────────────────────────────────────────────
    #  PIE CHART
    # ─────────────────────────────────────────────────────────────
    def graph_pie(self):
        self.clear()
        section_header(self.root,"[ PIE CHART : REVENUE ANALYSIS ]",NEON_O)

        confirmed=[b for b in self.data["bookings"] if b["status"]=="Confirmed"]
        fr=tk.Frame(self.root,bg=BG); fr.pack(fill="both",expand=True,padx=8,pady=4)

        fig=plt.figure(figsize=(14,5),facecolor="#050810")
        gs=gridspec.GridSpec(1,2,figure=fig,wspace=0.3)
        ax1=fig.add_subplot(gs[0,0])
        ax2=fig.add_subplot(gs[0,1])

        neon_cols=[NEON_C,NEON_P,NEON_G,NEON_O,NEON_R,NEON_Y,"#FF80AB","#80D8FF"]

        # ── left: revenue by bus
        rev={}
        for b in confirmed:
            rev[b["bus_id"]]=rev.get(b["bus_id"],0)+b["total"]
        if rev:
            lbls=list(rev.keys()); vals=list(rev.values())
            ax1.set_facecolor("#050A14")
            wedges,texts,ats=ax1.pie(vals,labels=lbls,autopct="%1.1f%%",
                colors=neon_cols[:len(lbls)],startangle=140,
                pctdistance=0.78,
                wedgeprops=dict(edgecolor="#050810",linewidth=2.5,
                                antialiased=True))
            for t in texts:  t.set_color(WHITE);  t.set_fontsize(9)
            for a in ats:
                a.set_color("#050810"); a.set_fontsize(8); a.set_fontweight("bold")
            ax1.set_title("Revenue by Bus",color=NEON_O,fontsize=13,pad=14,
                         fontfamily="monospace",fontweight="bold")

        # ── right: cash vs online
        cash=sum(b["total"] for b in confirmed if b["payment"]=="Cash")
        onl =sum(b["total"] for b in confirmed if b["payment"]=="Online")
        ax2.set_facecolor("#050A14")
        wedges2,ts2,ats2=ax2.pie([cash,onl],labels=["Cash","Online"],
            autopct="%1.1f%%",colors=[NEON_G,NEON_C],
            startangle=90,pctdistance=0.72,
            wedgeprops=dict(edgecolor="#050810",linewidth=2.5),
            explode=(0.06,0.06))
        for t in ts2:  t.set_color(WHITE); t.set_fontsize(10); t.set_fontweight("bold")
        for a in ats2: a.set_color("#050810"); a.set_fontsize(9); a.set_fontweight("bold")
        ax2.set_title("Cash vs Online Revenue",color=NEON_O,fontsize=13,pad=14,
                     fontfamily="monospace",fontweight="bold")

        total=cash+onl
        fig.text(0.5,0.01,
            f"Total Revenue: Rs.{total:,}   |   Cash: Rs.{cash:,}   |   Online: Rs.{onl:,}",
            ha="center",color=MUTED,fontsize=10,fontfamily="monospace")

        plt.tight_layout(pad=2,rect=[0,0.05,1,1])
        FigureCanvasTkAgg(fig,master=fr).get_tk_widget().pack(fill="both",expand=True)
        NeonButton(self.root,"[ BACK ]",self.show_graphs_menu,NEON_O,w=160,h=38).pack(pady=6)


# ═══════════════════════════════════════════════════════════════
#  ENTRY POINT
# ═══════════════════════════════════════════════════════════════
if __name__ == "__main__":
    root = tk.Tk()
    BusApp(root)
    root.mainloop()
