"""Build the HS-11036 press-fit heat sink (a plain bagel) in Blender. Run headless:
    blender -b --factory-startup -P tools/build_bagel.py
Writes lib/3d/Heatsink_Bagel_HS-11036_D110mm_H36mm.wrl (per-vertex colour, for KiCad), artwork/bagel/HS-11036.blend and
docs/images/bagel-heatsink.png. The .step of the same name is the smooth nominal envelope and is not made here.
Envelope from DS-HS-11036: 110 mm outside, 30 mm hole, 36 mm tall, sitting on z = 0. The deck-flattened base, the lumps
and every colour are artistic. VRML units are 0.1 inch (KiCad convention)."""
import bpy, os, math, random
from mathutils import Vector, noise

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = 'Heatsink_Bagel_HS-11036_D110mm_H36mm'
NU, NV = 320, 128                                         # around the ring, around the section
random.seed(11036)


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(a, b, x):
    t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t)
def mix(a, b, t): return tuple(p + (q - p) * t for p, q in zip(a, b))
def fbm(p, scale, octaves=4): return noise.fractal(Vector(p) / scale, 1.0, 2.0, octaves)


# blisters: small bumps in the boiled crust, on the crown and flanks
blisters = [(random.uniform(0, 2 * math.pi), random.uniform(0.0, math.pi), random.uniform(1.0, 2.6),
             random.uniform(0.2, 0.5)) for _ in range(150)]


def section(v):
    """(radial, height) of the undisturbed section at angle v: an ellipse whose underside went flat on the deck."""
    c, s = math.cos(v), math.sin(v)
    if s >= 0:
        return 35 + 20 * c, 17 + 19 * s
    z = 17 + 23 * s
    return 35 + 20 * c, 0.5 * (z + math.sqrt(z * z + 6.0))      # soft floor at 0


pos = []
for i in range(NU):
    u = 2 * math.pi * i / NU
    cu, su = math.cos(u), math.sin(u)
    for j in range(NV):
        v = 2 * math.pi * j / NV
        r, z = section(v)
        c, s = math.cos(v), math.sin(v)
        p = (r * cu, r * su, z)
        free = smooth(0.5, 7, z)                          # the part on the deck stays flat
        d = 1.5 * fbm(p, 42, 2) * free + 0.22 * fbm(p, 6, 3)
        inner = smooth(0.2, 0.95, -c)                      # puckers where the dough ring was closed around the hole
        d -= inner * free * 0.7 * abs(noise.noise(Vector((cu * 2.6, su * 2.6, z / 30))))* 2
        seam = math.exp(-((u - 2.3) / 0.07) ** 2)          # the overlap of the rolled rope
        d -= 0.5 * seam * free
        for bu, bv, br, bh in blisters:
            if abs(v - bv) > 0.3:
                continue
            du = (u - bu + math.pi) % (2 * math.pi) - math.pi
            q = ((du * r) ** 2 + ((v - bv) * 19) ** 2) / (br * br)
            if q < 4:
                d += bh * math.exp(-q * 1.5)
        pos.append([r + c * d, z + s * d * free, u, v, d])

# bring the lumpy result back to the datasheet envelope
r0, r1 = min(p[0] for p in pos), max(p[0] for p in pos)
z0, z1 = min(p[1] for p in pos), max(p[1] for p in pos)
verts = []
for p in pos:
    r = 15 + (p[0] - r0) * 40 / (r1 - r0)
    z = (p[1] - z0) * 36 / (z1 - z0)
    verts.append((r * math.cos(p[2]), r * math.sin(p[2]), z))

# sRGB crust colours
CROWN, TOAST, GOLD, PALE, CREAM, BASE, SCORCH = [tuple(c / 255 for c in x) for x in (
    (176, 104, 44), (138, 74, 29), (206, 143, 73), (226, 178, 112), (236, 202, 146), (182, 122, 64), (126, 72, 32))]
cols = []
for (x, y, z), (_, _, u, v, d) in zip(verts, pos):
    p = (x, y, z)
    c, s = math.cos(v), math.sin(v)
    n1, n2 = fbm(p, 24, 3), fbm((x + 90, y, z), 7, 2)
    if s >= 0 or z > 4:
        h = z / 36 + 0.10 * n1
        col = mix(PALE, GOLD, smooth(0.10, 0.48, h))
        col = mix(col, CROWN, smooth(0.45, 0.90, h))
        col = mix(col, TOAST, 0.55 * smooth(0.15, 0.7, n1) * smooth(0.6, 0.95, h))
        col = mix(col, CREAM, 0.6 * smooth(0.45, 1.0, -c) * (1 - smooth(0.55, 0.9, h)))        # pale hole wall
        col = mix(col, CREAM, 0.35 * smooth(0.5, 1.0, c) * (1 - smooth(0.25, 0.6, h)))         # pale waist
    else:
        col = PALE
    flat = 1 - smooth(0.6, 5.0, z)                                                            # deck side
    base = mix(BASE, SCORCH, 0.75 * smooth(-0.1, 0.7, n1 + 0.5 * n2))
    col = mix(col, base, flat)
    col = mix(col, TOAST, 0.16 * smooth(0.1, 0.8, n2) * smooth(0.2, 0.7, z / 36))                                        # fine mottling
    col = mix(col, CREAM, 0.16 * smooth(0.1, 0.7, -n2))
    col = mix(col, TOAST, 0.18 * smooth(0.25, 0.6, d) * smooth(0.4, 0.8, z / 36))             # blisters catch the heat
    cols.append(tuple(clamp(k) for k in col))

quads = [(i * NV + j, (i + 1) % NU * NV + j, (i + 1) % NU * NV + (j + 1) % NV, i * NV + (j + 1) % NV)
         for i in range(NU) for j in range(NV)]

# ---------------------------------------------------------------- VRML for KiCad
k = 1 / 2.54


def kicad(c):
    """KiCad's viewer lights brighter and more saturated than Cycles: darken and grey the crust to match."""
    y = 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]
    return tuple(0.80 * (0.84 * x + 0.16 * y) for x in c)


with open(f'{ROOT}/lib/3d/{NAME}.wrl', 'w') as fh:
    fh.write('#VRML V2.0 utf8\n# generated by tools/build_bagel.py\nShape { appearance Appearance { material Material { '
             'diffuseColor 0.720 0.450 0.210 specularColor 0.12 0.10 0.07 shininess 0.2 } }\n geometry IndexedFaceSet { '
             'solid TRUE ccw TRUE creaseAngle 1.2 colorPerVertex TRUE coord Coordinate { point [\n')
    fh.write(',\n'.join('%.4f %.4f %.4f' % (x * k, y * k, z * k) for x, y, z in verts))
    fh.write('] } color Color { color [\n' + ',\n'.join('%.3f %.3f %.3f' % kicad(c) for c in cols) + '] } coordIndex [\n')
    fh.write(',\n'.join('%d,%d,%d,-1,%d,%d,%d,-1' % (a, b, c, a, c, d) for a, b, c, d in quads) + '] } }\n')

# ---------------------------------------------------------------- Blender scene (1 unit = 1 mm)
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
me = bpy.data.meshes.new('HS-11036')
me.from_pydata(verts, [], quads)
for poly in me.polygons:
    poly.use_smooth = True
lin = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
attr = me.color_attributes.new('Crust', 'FLOAT_COLOR', 'POINT')
attr.data.foreach_set('color', [w for c in cols for w in (lin(c[0]), lin(c[1]), lin(c[2]), 1.0)])
bagel = bpy.data.objects.new('HS-11036', me)
scene = bpy.context.scene
scene.collection.objects.link(bagel)
sub = bagel.modifiers.new('Smooth', 'SUBSURF'); sub.levels = 0; sub.render_levels = 1

mat = bpy.data.materials.new('Bagel crust'); mat.use_nodes = True
nt = mat.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
ca = nt.nodes.new('ShaderNodeVertexColor'); ca.layer_name = 'Crust'
nt.links.new(ca.outputs['Color'], b.inputs['Base Color'])
b.inputs['Roughness'].default_value = 0.42
b.inputs['Subsurface Weight'].default_value = 0.08
b.inputs['Subsurface Radius'].default_value = (2.0, 0.9, 0.4)
tc = nt.nodes.new('ShaderNodeTexCoord')
ns = nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 0.9; ns.inputs['Detail'].default_value = 6
bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.25; bp.inputs['Distance'].default_value = 0.4
nt.links.new(tc.outputs['Object'], ns.inputs['Vector']); nt.links.new(ns.outputs[0], bp.inputs['Height'])
nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
me.materials.append(mat)

bpy.ops.mesh.primitive_plane_add(size=2000); table = bpy.context.object; table.name = 'Table'
tm = bpy.data.materials.new('Table'); tm.use_nodes = True
tb = next(n for n in tm.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
tb.inputs['Base Color'].default_value = (0.8, 0.8, 0.8, 1); tb.inputs['Roughness'].default_value = 0.8
table.data.materials.append(tm)


def aim(o, target):
    o.rotation_euler = (Vector(target) - o.location).to_track_quat('-Z', 'Y').to_euler()


for n, loc, power, size in (('Key', (-160, -120, 230), 480000, 120), ('Fill', (220, -120, 120), 110000, 200), ('Rim', (60, 240, 150), 200000, 120)):
    ld = bpy.data.lights.new(n, 'AREA'); ld.energy = power; ld.size = size
    lo = bpy.data.objects.new(n, ld); lo.location = loc; aim(lo, (0, 0, 10)); scene.collection.objects.link(lo)
cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera'))
cam.data.lens = 70; cam.data.clip_end = 5000; cam.location = (60, -235, 170); aim(cam, (0, 0, 14))
scene.collection.objects.link(cam); scene.camera = cam
w = bpy.data.worlds.new('World'); scene.world = w; w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
bg.inputs[0].default_value = (1, 1, 1, 1); bg.inputs[1].default_value = 0.3
scene.unit_settings.scale_length = 0.001; scene.unit_settings.length_unit = 'MILLIMETERS'
scene.render.engine = 'CYCLES'; scene.cycles.samples = 96; scene.cycles.use_denoising = True
scene.render.resolution_x, scene.render.resolution_y = 1000, 750
scene.view_settings.view_transform = 'Standard'
bpy.ops.wm.save_as_mainfile(filepath=f'{ROOT}/artwork/bagel/HS-11036.blend', compress=True)
scene.render.filepath = f'{ROOT}/docs/images/bagel-heatsink.png'
bpy.ops.render.render(write_still=True)
xs = [p[2] for p in verts]; rs = [math.hypot(p[0], p[1]) for p in verts]
print('bagel: r %.2f-%.2f mm, z %.2f-%.2f mm, %d faces' % (min(rs), max(rs), min(xs), max(xs), len(quads)))
