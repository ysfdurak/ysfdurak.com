"""Mal kabul seti: kabul ofisi + pencere, 6 rampali depo duvari (4 kabul, 2 sevkiyat),
yanasmis tirlar, kapida tir sirasi, iceride koli yiginlari, basit karakter figurleri.
Birimler metre. Avlu y<0, depo ici y>0. Rampa yuksekligi 1.2 m."""
import bpy, math, random, sys, os
from mathutils import Vector

random.seed(7)
OUT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "/home/claude/blender/out"
os.makedirs(OUT, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ---------- yardimcilar ----------
MATS = {}
def mat(name, color, rough=0.6, metal=0.0, emit=None, emit_str=0.0, alpha=1.0):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = emit_str
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
        b.inputs["Specular IOR Level"].default_value = 0.08
    MATS[name] = m
    return m

def box(name, size, loc, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.active_object; o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(m)
    return o

def cyl(name, r, depth, loc, m, rot=(0, 0, 0), verts=24):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.active_object; o.name = name
    o.data.materials.append(m)
    return o

def sphere(name, r, loc, m, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=24, ring_count=12)
    o = bpy.context.active_object; o.name = name
    o.scale = scale
    o.data.materials.append(m)
    bpy.ops.object.shade_smooth()
    return o

def collection(name):
    c = bpy.data.collections.new(name); sc.collection.children.link(c); return c

def move_to(objs, coll):
    for o in objs:
        for c in o.users_collection: c.objects.unlink(o)
        coll.objects.link(o)

# ---------- malzemeler ----------
M = dict(
    asfalt=mat("Asfalt_islak", (0.035, 0.037, 0.04), rough=0.18),
    beton=mat("Beton", (0.42, 0.42, 0.40), rough=0.85),
    zemin=mat("Depo_zemin", (0.28, 0.28, 0.27), rough=0.45),
    cephe=mat("Cephe_panel", (0.62, 0.64, 0.66), rough=0.55, metal=0.3),
    kepenk=mat("Kepenk", (0.25, 0.32, 0.42), rough=0.45, metal=0.5),
    sari=mat("Sari_isaret", (0.85, 0.62, 0.05), rough=0.5),
    lastik=mat("Lastik_tampon", (0.02, 0.02, 0.02), rough=0.8),
    dorse=mat("Dorse_beyaz", (0.78, 0.79, 0.8), rough=0.4),
    kabin=mat("Kabin", (0.55, 0.08, 0.06), rough=0.3, metal=0.4),
    kabin2=mat("Kabin2", (0.08, 0.18, 0.4), rough=0.3, metal=0.4),
    kabin3=mat("Kabin3", (0.85, 0.85, 0.85), rough=0.3, metal=0.3),
    cam_tir=mat("Tir_cami", (0.02, 0.03, 0.04), rough=0.05),
    far=mat("Far", (1, 1, 1), emit=(1, 0.95, 0.85), emit_str=40),
    stop=mat("Stop", (1, 0.1, 0.05), emit=(1, 0.05, 0.02), emit_str=15),
    ofis_duvar=mat("Ofis_duvar", (0.78, 0.76, 0.72), rough=0.8),
    pencere=mat("Pencere_cami", (0.7, 0.8, 0.85), rough=0.0, alpha=0.05),
    cerceve=mat("Pencere_cerceve", (0.15, 0.15, 0.16), rough=0.4, metal=0.6),
    masa=mat("Masa", (0.45, 0.33, 0.22), rough=0.6),
    kagit=mat("Kagit", (0.92, 0.92, 0.88), rough=0.9),
    telefon=mat("Telefon", (0.01, 0.01, 0.01), rough=0.2),
    cay=mat("Cay", (0.5, 0.12, 0.03), rough=0.05, alpha=0.7),
    ekran=mat("Ekran", (0.02, 0.02, 0.03), emit=(0.35, 0.5, 0.65), emit_str=0.5),
    koli=[mat("Koli_a", (0.48, 0.32, 0.17), 0.85), mat("Koli_b", (0.55, 0.38, 0.2), 0.85),
          mat("Koli_c", (0.42, 0.28, 0.15), 0.85)],
    bant=mat("Koli_bant", (0.6, 0.45, 0.25), rough=0.3),
    ten=mat("Ten", (0.62, 0.44, 0.33), rough=0.55),
    sac=mat("Sac_koyu", (0.04, 0.03, 0.025), rough=0.7),
    lacivert=mat("Lacivert_gomlek", (0.06, 0.09, 0.2), rough=0.8),
    turuncu=mat("Turuncu_yelek", (1.0, 0.32, 0.02), rough=0.6),
    yesil=mat("Yesil_mont", (0.12, 0.2, 0.1), rough=0.8),
    pantolon=mat("Koyu_pantolon", (0.05, 0.05, 0.06), rough=0.8),
    kep=mat("Koyu_kep", (0.04, 0.04, 0.05), rough=0.8),
    biyik=mat("Gri_biyik", (0.45, 0.44, 0.42), rough=0.9),
    sari_yelek=mat("Sari_yelek", (0.85, 0.9, 0.05), rough=0.6),
    gri_tisort=mat("Gri_tisort", (0.3, 0.3, 0.32), rough=0.8),
    raf=mat("Raf_mavi", (0.1, 0.2, 0.55), rough=0.4, metal=0.6),
    raf_kiris=mat("Raf_turuncu", (0.9, 0.35, 0.05), rough=0.4, metal=0.6),
)

# ---------- avlu ve bina ----------
C_SET = collection("Set_Mekan")
objs = []
objs.append(box("Avlu_asfalt", (160, 120, 0.1), (10, -55, -0.05), M["asfalt"]))
DOCK_H = 1.2
BW, BD = 60, 50          # depo genisligi (x), derinligi (y)
BX0 = -3                 # depo duvarinin basladigi x
objs.append(box("Depo_zemin", (BW, BD, DOCK_H), (BX0 + BW / 2, BD / 2, DOCK_H / 2), M["zemin"]))
WALL_H = 10.0
DOOR_W, DOOR_H = 3.0, 3.0
DOOR_X = [3 + i * 4.5 for i in range(6)]       # 0-3 kabul, 4-5 sevkiyat
# on duvar: kapi bosluklari etrafinda paneller
segs = []
xs = [BX0] + sum([[x - DOOR_W / 2, x + DOOR_W / 2] for x in DOOR_X], []) + [BX0 + BW]
for i in range(0, len(xs), 2):
    a, b = xs[i], xs[i + 1]
    if b - a > 0.01:
        objs.append(box(f"Duvar_parca_{i}", (b - a, 0.3, WALL_H), ((a + b) / 2, 0.15, WALL_H / 2), M["cephe"]))
for i, x in enumerate(DOOR_X):
    top = DOCK_H + DOOR_H
    objs.append(box(f"Kapi_ust_{i}", (DOOR_W, 0.3, WALL_H - top), (x, 0.15, top + (WALL_H - top) / 2), M["cephe"]))
    objs.append(box(f"Kapi_alt_{i}", (DOOR_W, 0.3, DOCK_H), (x, 0.15, DOCK_H / 2), M["beton"]))
    # tampon ve sari isaret
    for s in (-1, 1):
        objs.append(box(f"Tampon_{i}_{s}", (0.25, 0.2, 0.5), (x + s * 1.3, -0.1, DOCK_H - 0.3), M["lastik"]))
    objs.append(box(f"Isaret_{i}", (DOOR_W + 0.4, 0.05, 0.12), (x, -0.02, top + 0.15), M["sari"]))
    if i >= 4:  # sevkiyat kapilari kapali
        objs.append(box(f"Kepenk_{i}", (DOOR_W, 0.08, DOOR_H), (x, 0.32, DOCK_H + DOOR_H / 2), M["kepenk"]))
    # rampa ustu lamba
    bpy.ops.object.light_add(type="SPOT", location=(x, -0.6, top + 0.6), rotation=(math.radians(-35), 0, 0))
    L = bpy.context.active_object; L.name = f"Rampa_lamba_{i}"
    L.data.energy = 600; L.data.color = (1, 0.85, 0.6); L.data.spot_size = math.radians(80); objs.append(L)
# yan ve arka duvarlar, cati
objs.append(box("Duvar_sol", (0.3, BD, WALL_H), (BX0, BD / 2, WALL_H / 2), M["cephe"]))
objs.append(box("Duvar_sag", (0.3, BD, WALL_H), (BX0 + BW, BD / 2, WALL_H / 2), M["cephe"]))
objs.append(box("Duvar_arka", (BW, 0.3, WALL_H), (BX0 + BW / 2, BD, WALL_H / 2), M["cephe"]))
objs.append(box("Cati", (BW, BD, 0.3), (BX0 + BW / 2, BD / 2, WALL_H), M["cephe"]))
move_to(objs, C_SET)

# ---------- kabul ofisi (zemin seviyesinde, depo duvarina bitisik) ----------
C_OFIS = collection("Kabul_Ofisi")
objs = []
OX0, OX1, OY0, OY1, OH = -9.0, -3.2, -4.0, 0.0, 2.9
WX, WW, WZ0, WZ1 = -6.0, 1.8, 1.0, 2.1     # pencere merkezi, genislik, alt, ust
T = 0.2
objs.append(box("Ofis_zemin", (OX1 - OX0, OY1 - OY0, 0.05), ((OX0 + OX1) / 2, (OY0 + OY1) / 2, 0.025), M["beton"]))
objs.append(box("Ofis_tavan", (OX1 - OX0, OY1 - OY0, T), ((OX0 + OX1) / 2, (OY0 + OY1) / 2, OH), M["ofis_duvar"]))
# on duvar (avluya bakan) pencere boslugu ile
y = OY0
objs.append(box("Ofis_on_sol", (WX - WW / 2 - OX0, T, OH), ((OX0 + WX - WW / 2) / 2, y, OH / 2), M["ofis_duvar"]))
objs.append(box("Ofis_on_sag", (OX1 - (WX + WW / 2), T, OH), ((WX + WW / 2 + OX1) / 2, y, OH / 2), M["ofis_duvar"]))
objs.append(box("Ofis_on_alt", (WW, T, WZ0), (WX, y, WZ0 / 2), M["ofis_duvar"]))
objs.append(box("Ofis_on_ust", (WW, T, OH - WZ1), (WX, y, WZ1 + (OH - WZ1) / 2), M["ofis_duvar"]))
objs.append(box("Pencere_cam", (WW, 0.02, WZ1 - WZ0), (WX, y, (WZ0 + WZ1) / 2), M["pencere"]))
objs.append(box("Pencere_esik", (WW + 0.1, 0.35, 0.05), (WX, y, WZ0), M["cerceve"]))
for s in (-1, 1):
    objs.append(box(f"Pencere_dikme_{s}", (0.05, T + 0.02, WZ1 - WZ0), (WX + s * WW / 2, y, (WZ0 + WZ1) / 2), M["cerceve"]))
objs.append(box("Ofis_yan_sol", (T, OY1 - OY0, OH), (OX0, (OY0 + OY1) / 2, OH / 2), M["ofis_duvar"]))
objs.append(box("Ofis_yan_sag", (T, OY1 - OY0, OH), (OX1, (OY0 + OY1) / 2, OH / 2), M["ofis_duvar"]))
objs.append(box("Ofis_arka", (OX1 - OX0, T, OH), ((OX0 + OX1) / 2, OY1 - 0.05, OH / 2), M["ofis_duvar"]))
# masa pencerenin onunda
DY = OY0 + 0.75
objs.append(box("Masa_ust", (2.0, 0.8, 0.04), (WX, DY, 0.76), M["masa"]))
for sx in (-0.95, 0.95):
    objs.append(box(f"Masa_ayak_{sx}", (0.05, 0.75, 0.74), (WX + sx, DY, 0.37), M["cerceve"]))
for k in range(7):  # dagnik irsaliyeler
    objs.append(box(f"Irsaliye_{k}", (0.21, 0.297, 0.002), (WX - 0.6 + random.uniform(-0.25, 0.9), DY + random.uniform(-0.2, 0.2), 0.781 + k * 0.002),
                    M["kagit"], rot=(0, 0, random.uniform(-0.6, 0.6))))
objs.append(box("Telefon", (0.075, 0.155, 0.009), (WX + 0.45, DY + 0.1, 0.786), M["telefon"], rot=(0, 0, 0.3)))
objs.append(cyl("Cay_bardagi", 0.03, 0.1, (WX - 0.75, DY - 0.15, 0.83), M["cay"]))
objs.append(box("Monitor", (0.55, 0.03, 0.34), (WX - 0.55, DY + 0.1, 1.0), M["ekran"], rot=(0, 0, math.radians(-30))))
objs.append(box("Monitor_ayak", (0.05, 0.05, 0.2), (WX - 0.55, DY + 0.08, 0.88), M["cerceve"]))
objs.append(box("Sandalye_oturak", (0.5, 0.5, 0.08), (WX - 0.2, DY + 0.75, 0.48), M["telefon"]))
objs.append(box("Sandalye_sirt", (0.5, 0.06, 0.55), (WX - 0.2, DY + 1.0, 0.8), M["telefon"]))
# dosya dolabi ve pano
objs.append(box("Dolap", (0.9, 0.45, 1.9), (OX0 + 0.6, OY1 - 0.4, 0.95), M["cephe"]))
objs.append(box("Pano", (1.2, 0.02, 0.8), (OX1 - 1.2, OY1 - 0.12, 1.6), M["kagit"]))
# tavan lambasi (sicak, yorgun isik)
bpy.ops.object.light_add(type="AREA", location=(WX, (OY0 + OY1) / 2, OH - 0.15))
L = bpy.context.active_object; L.name = "Ofis_tavan_lamba"
L.data.energy = 160; L.data.size = 1.2; L.data.color = (1, 0.78, 0.5); objs.append(L)
move_to(objs, C_OFIS)

# ---------- tirlar ----------
C_TIR = collection("Tirlar")
def tir(name, base, yaw, kabin_mat, far_acik=True):
    """base: dorsenin arka orta noktasi (zeminde). yaw: tirin burnunun baktigi yon (radyan, 0 = +y)."""
    parts = []
    L_D, W, H_D = 13.6, 2.5, 2.7
    def P(local):  # yerel (x yana, y ileri, z) -> dunya
        lx, ly, lz = local
        c, s = math.cos(yaw), math.sin(yaw)
        return Vector((base[0] + lx * c - ly * s, base[1] + lx * s + ly * c, lz))
    rz = yaw
    parts.append(box(f"{name}_dorse", (W, L_D, H_D), P((0, L_D / 2, DOCK_H + H_D / 2)), M["dorse"], rot=(0, 0, rz)))
    parts.append(box(f"{name}_sasi", (1.0, L_D + 3.5, 0.3), P((0, (L_D + 3.5) / 2, 0.95)), M["lastik"], rot=(0, 0, rz)))
    cy = L_D + 1.9
    parts.append(box(f"{name}_kabin", (W, 2.3, 2.6), P((0, cy, 1.0 + 1.3)), kabin_mat, rot=(0, 0, rz)))
    parts.append(box(f"{name}_on_cam", (W - 0.3, 0.05, 1.0), P((0, cy + 1.16, 2.85)), M["cam_tir"], rot=(0, 0, rz)))
    for sx in (-1, 1):
        parts.append(box(f"{name}_yan_cam_{sx}", (0.05, 1.0, 0.8), P((sx * (W / 2 + 0.01), cy + 0.5, 2.8)), M["cam_tir"], rot=(0, 0, rz)))
        if far_acik:
            parts.append(box(f"{name}_far_{sx}", (0.35, 0.04, 0.18), P((sx * 0.85, cy + 1.17, 1.3)), M["far"], rot=(0, 0, rz)))
        parts.append(box(f"{name}_stop_{sx}", (0.25, 0.04, 0.15), P((sx * 1.0, -0.03, 1.05)), M["stop"], rot=(0, 0, rz)))
        for wy in (1.2, 2.6, 4.0, cy - 0.5, cy + 0.6):
            parts.append(cyl(f"{name}_teker_{sx}_{wy}", 0.5, 0.35, P((sx * 1.05, wy, 0.5)), M["lastik"], rot=(0, math.radians(90), rz)))
    if far_acik:
        bpy.ops.object.light_add(type="SPOT", location=P((0, cy + 1.4, 1.3)), rotation=(math.radians(90), 0, rz + math.pi))
        Lf = bpy.context.active_object; Lf.name = f"{name}_far_isigi"
        Lf.data.energy = 2500; Lf.data.spot_size = math.radians(55); Lf.data.color = (1, 0.95, 0.85)
        Lf.rotation_euler = (math.radians(85), 0, rz)
        parts.append(Lf)
    move_to(parts, C_TIR)

kabinler = [M["kabin"], M["kabin2"], M["kabin3"]]
# rampaya yanasmis 4 tir (burnu avluya, -y)
for i in range(4):
    tir(f"Rampa{i+1}_tir", (DOOR_X[i], -0.35), math.pi, kabinler[i % 3], far_acik=False)
# kapida bekleyen sira: pencereden gorunecek hatta, burunlari depoya (+y) bakiyor
for k in range(6):
    yb = -16 - k * 19.5 - 13.6 - 3.8
    tir(f"Sira{k+1}_tir", (-6.3 + random.uniform(-0.3, 0.3), yb), 0, kabinler[(k + 1) % 3])
# ikinci sira sag tarafta
for k in range(4):
    yb = -24 - k * 19.5 - 13.6 - 3.8
    tir(f"Sira2_{k+1}_tir", (6.0, yb), 0, kabinler[k % 3])

# ---------- iceride koli yigini (alinmayi bekleyen, yer kaplayan) ----------
C_KOLI = collection("Koli_yiginlari")
proto = {}
def koli(loc, rot, mi):
    key = mi
    if key not in proto:
        o = box(f"Koli_proto_{mi}", (0.6, 0.4, 0.4), (0, 0, -50), M["koli"][mi])
        proto[key] = o; move_to([o], C_KOLI)
    o = proto[key].copy(); o.location = loc; o.rotation_euler = (0, 0, rot)
    C_KOLI.objects.link(o); return o
for i in range(4):
    x0 = DOOR_X[i]
    # kapinin hemen icinde ve yanlarinda duzensiz istifler
    for gx in range(-3, 4):
        for gy in range(0, 5):
            h = random.choice([1, 2, 3, 3, 4, 4, 5]) if abs(gx) > 1 or gy > 1 else random.choice([0, 0, 1])
            for z in range(h):
                koli((x0 + gx * 0.66 + random.uniform(-0.05, 0.05), 2.2 + gy * 0.45 + random.uniform(-0.04, 0.04),
                      DOCK_H + 0.2 + z * 0.405), random.uniform(-0.12, 0.12), random.randrange(3))
# arka planda raflar
C_RAF = collection("Raflar")
objs = []
for r in range(6):
    yr = 14 + r * 5
    for bx in range(10):
        xr = 0 + bx * 2.8
        for s in (-0.5, 0.5):
            objs.append(box(f"Raf_dikme_{r}_{bx}_{s}", (0.1, 0.1, 7), (xr - 1.35, yr + s, DOCK_H + 3.5), M["raf"]))
        for lv in range(4):
            objs.append(box(f"Raf_kiris_{r}_{bx}_{lv}", (2.7, 1.1, 0.08), (xr, yr, DOCK_H + 0.2 + lv * 1.8), M["raf_kiris"]))
move_to(objs, C_RAF)
for k in range(4):  # ic aydinlatma
    bpy.ops.object.light_add(type="AREA", location=(8 + k * 12, 10, WALL_H - 0.5))
    L = bpy.context.active_object; L.name = f"Depo_tavan_{k}"; L.data.energy = 1400; L.data.size = 6
    L.data.color = (0.95, 0.97, 1.0); move_to([L], C_SET)

# ---------- karakterler (basit figur) ----------
C_KIS = collection("Karakterler")
def figur(name, pos, yaw, gomlek, yelek=None, pantolon=None, kep=False, biyik=False, sac=True,
          sag_kol=0.0, sol_kol=0.0, bas_egim=0.0, boy=1.76, kucak_koli=False):
    """sag_kol/sol_kol: kolun one kalkma acisi (derece). bas_egim: + asagi bakar."""
    parts = []
    pantolon = pantolon or M["pantolon"]
    k = boy / 1.76
    def P(lx, ly, lz):
        c, s = math.cos(yaw), math.sin(yaw)
        return Vector((pos[0] + lx * c - ly * s, pos[1] + lx * s + ly * c, pos[2] + lz * k))
    for sx in (-0.11, 0.11):
        parts.append(cyl(f"{name}_bacak_{sx}", 0.085, 0.86 * k, P(sx, 0, 0.43), pantolon, rot=(0, 0, yaw), verts=12))
    gov = cyl(f"{name}_govde", 0.2, 0.62 * k, P(0, 0, 1.17), gomlek, rot=(0, 0, yaw)); gov.scale = (1, 0.62, 1); parts.append(gov)
    if yelek:
        y = cyl(f"{name}_yelek", 0.212, 0.5 * k, P(0, 0, 1.2), yelek, rot=(0, 0, yaw)); y.scale = (1, 0.64, 1); parts.append(y)
    for sx, aci in ((-0.25, sol_kol), (0.25, sag_kol)):
        a = math.radians(aci)
        omuz = P(sx, 0, 1.44)
        L = 0.62 * k
        kol = cyl(f"{name}_kol_{sx}", 0.06, L, omuz, gomlek, verts=12)
        kol.rotation_euler = (a, 0, yaw)  # kol omuzdan asagi sarkiyor; a ile one kalkar
        # merkez omuzdan yarim boy uzakta olmali
        d = Vector((0, math.sin(a) * L / 2, -math.cos(a) * L / 2))
        d.rotate(kol.rotation_euler.to_matrix().to_euler()) if False else None
        c, s = math.cos(yaw), math.sin(yaw)
        kol.location = omuz + Vector((-d.y * s, d.y * c, d.z))
        parts.append(kol)
        el = sphere(f"{name}_el_{sx}", 0.055, omuz + Vector((-2 * d.y * s, 2 * d.y * c, 2 * d.z)), M["ten"]); parts.append(el)
    parts.append(cyl(f"{name}_boyun", 0.05, 0.1, P(0, 0, 1.53), M["ten"], verts=12))
    bas_m = P(0, 0.02 * math.sin(math.radians(bas_egim)), 1.66)
    bas = sphere(f"{name}_bas", 0.11, bas_m, M["ten"], scale=(0.9, 1.0, 1.15)); parts.append(bas)
    c, s = math.cos(yaw), math.sin(yaw)
    ileri = Vector((-s, c, 0))
    if sac:
        h = sphere(f"{name}_sac", 0.115, bas_m + Vector((0, 0, 0.035)) - ileri * 0.012, M["sac"], scale=(0.92, 1.0, 0.85)); parts.append(h)
    if kep:
        parts.append(cyl(f"{name}_kep", 0.112, 0.08, bas_m + Vector((0, 0, 0.1)), M["kep"], verts=16))
        siper = box(f"{name}_kep_siper", (0.16, 0.12, 0.015), bas_m + Vector((0, 0, 0.075)) + ileri * 0.13, M["kep"], rot=(0, 0, yaw)); parts.append(siper)
    if biyik:
        parts.append(box(f"{name}_biyik", (0.07, 0.02, 0.018), bas_m + ileri * 0.098 + Vector((0, 0, -0.035)), M["biyik"], rot=(0, 0, yaw)))
    for sx in (-0.035, 0.035):  # gozler: yuz yonunu okumak icin
        parts.append(sphere(f"{name}_goz_{sx}", 0.012, bas_m + ileri * 0.096 + Vector((sx * c, sx * s, 0.02 - 0.02 * bas_egim / 30)), M["telefon"]))
    if kucak_koli:
        o = box(f"{name}_koli", (0.6, 0.4, 0.4), P(0, 0.32, 1.12), M["koli"][0], rot=(0, 0, yaw)); parts.append(o)
    move_to(parts, C_KIS)

# Sinan: masanin arkasinda, pencereye (-y) bakiyor, basi yukari kalkmis
figur("Sinan", (WX + 0.6, DY + 0.55, 0), math.pi, M["lacivert"], yelek=M["turuncu"], sag_kol=20, sol_kol=15, bas_egim=-5)
# Sofor: pencerenin disinda, ice (+y) bakiyor, sag eli cama vuruyor
figur("Sofor", (WX + 0.15, OY0 - 0.55, 0), 0, M["yesil"], kep=True, biyik=True, sac=False, sag_kol=95, boy=1.74)
# Ali ve ekip: iceride kapi agzinda koli tasiyor
figur("Ali", (DOOR_X[1] + 0.4, 1.3, DOCK_H), math.pi, M["gri_tisort"], yelek=M["sari_yelek"], sag_kol=70, sol_kol=70, kucak_koli=True)
figur("Isci_2", (DOOR_X[0] - 0.6, 1.6, DOCK_H), math.pi * 0.8, M["gri_tisort"], yelek=M["sari_yelek"], sag_kol=70, sol_kol=70, kucak_koli=True)
figur("Isci_3", (DOOR_X[2] + 0.2, 0.9, DOCK_H), 0.2, M["lacivert"], yelek=M["sari_yelek"], sag_kol=70, sol_kol=70, kucak_koli=True)
figur("Isci_4", (DOOR_X[3] - 0.3, 1.5, DOCK_H), math.pi * 1.2, M["gri_tisort"], yelek=M["sari_yelek"], sag_kol=10, sol_kol=10)

# ---------- dunya: kapali, yagmurlu sabah ----------
w = bpy.data.worlds.new("Yagmurlu_sabah"); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.16, 0.2, 0.25, 1); bg.inputs["Strength"].default_value = 0.7
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(60), 0, math.radians(30)))
S = bpy.context.active_object; S.name = "Bulutlu_gok"; S.data.energy = 0.9; S.data.color = (0.75, 0.85, 1.0); S.data.angle = math.radians(30)
move_to([S], C_SET)

# ---------- kameralar (her biri bir Flow plani icin referans) ----------
C_KAM = collection("Kameralar")
def kamera(name, loc, hedef, lens=35):
    cam = bpy.data.cameras.new(name); cam.lens = lens; cam.dof.use_dof = False
    o = bpy.data.objects.new(name, cam); C_KAM.objects.link(o)
    o.location = loc
    d = Vector(hedef) - Vector(loc)
    o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return o
KAMS = [
    kamera("K1_Plan1_ofis_ici_pencere", (WX - 0.6, -0.7, 1.62), (WX - 0.1, OY0 - 8, 1.4), lens=24),
    kamera("K2_Plan3_sofor_omuz", (WX + 0.75, OY0 - 2.4, 1.85), (WX + 0.5, DY + 0.55, 1.45), lens=35),
    kamera("K3_Genel_avlu", (-40, -52, 17), (3, -10, 1.5), lens=30),
    kamera("K4_Ic_rampa_yigin", (11, 13, DOCK_H + 2.6), (8, 0, DOCK_H + 1.0), lens=24),
]

# ---------- render ayarlari ----------
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = int(os.environ.get("SAMPLES", 40))
sc.cycles.use_adaptive_sampling = True
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 4
sc.render.resolution_x, sc.render.resolution_y = int(os.environ.get("RX", 1280)), int(os.environ.get("RY", 720))
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.image_settings.file_format = "PNG"

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "mal_kabul_seti.blend"))
only = os.environ.get("ONLY")
for o in KAMS:
    if only and not o.name.startswith(only): continue
    sc.camera = o
    sc.render.filepath = os.path.join(OUT, o.name + ".png")
    bpy.ops.render.render(write_still=True)
    print("RENDER", o.name, flush=True)
