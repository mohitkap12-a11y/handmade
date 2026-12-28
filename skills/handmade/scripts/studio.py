#!/usr/bin/env python3
"""A small photo studio for Blender: real light, real edges, believable surfaces.

Use it to make the one picture a page is built around (references/design/making.md).
Needs Blender's Python: `blender -b -P your_scene.py`, or Python 3.13 with `pip install bpy`
(ask before installing anything). Copy this file beside your scene, then:

    from studio import *
    start(1600, 1000, ground="#c9ced0")
    cup = lathe(flowing([(0, 0), (.3, 0), (.36, .05), (.42, .45), (.44, .8), (.42, .81), (.39, .45), (.3, .1), (0, .08)], corners=(1,)), ceramic("#e8e4da"))
    light("window", at=(-3, -2, 3), size=2.5, power=350)
    camera(at=(1.6, -3.2, 1.7), look=(0, 0, .35), lens=70, fstop=4)
    shoot("cup.png", samples=48)            # 16 for a quick look, 40 to 64 for the last one

One unit is 10 cm. Build things at their true size: scale is what makes light look right.
"""
import math
import random

import bpy
from mathutils import Vector

RND = random.Random(7)


def rgb(c, a=1.0):
    """'#rrggbb' to linear, which is what Blender mixes in."""
    if not isinstance(c, str):
        return (*c[:3], a)
    c = c.lstrip("#")
    v = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return (*[x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v], a)


# ---------- the room ----------
def start(width=1600, height=1000, ground="#cfcac0", backdrop="sweep", world="#ffffff", ambient=.35, look="AgX", contrast="AgX - Medium High Contrast"):
    """Empty scene. backdrop: "sweep" (paper that curves up behind), "table" (flat to the horizon) or None (transparent, keeps the shadow)."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.use_denoising = True
    s.cycles.max_bounces = 8
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = width, height, 100
    s.view_settings.view_transform = look
    try:
        s.view_settings.look = contrast if look == "AgX" else "None"
    except TypeError:
        pass
    w = bpy.data.worlds.new("w")
    s.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes.get("Background") or w.node_tree.nodes.new("ShaderNodeBackground")
    bg.inputs[0].default_value, bg.inputs[1].default_value = rgb(world), ambient
    if backdrop == "sweep":
        pts = [(-14, 0)] + [(6 + 3 * math.sin(a), 3 - 3 * math.cos(a)) for a in [i * math.pi / 32 for i in range(17)]] + [(9, 16)]
        verts = [(x, y, z) for x in (-22, 22) for y, z in pts]
        n = len(pts)
        o = mesh("sweep", verts, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], paper(ground, grain=.15))
        smooth(o)
    elif backdrop == "table":
        mesh("table", [(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [(0, 1, 2, 3)], paper(ground, grain=.15))
    else:
        s.render.film_transparent = True
        o = mesh("catch", [(-30, -30, 0), (30, -30, 0), (30, 30, 0), (-30, 30, 0)], [(0, 1, 2, 3)], paper("#ffffff"))
        o.is_shadow_catcher = True
    return s


def light(name="key", at=(-3, -3, 4), look=(0, 0, 0), size=2.0, power=300, color="#fff4e6", size_y=None):
    """A softbox. Large and near is soft; small and far is hard. One key does most of the work."""
    d = bpy.data.lights.new(name, "AREA")
    d.energy, d.color, d.size = power, rgb(color)[:3], size
    if size_y:
        d.shape, d.size_y = "RECTANGLE", size_y
    o = put(bpy.data.objects.new(name, d), at, look)
    o.visible_camera = False
    return o


def sun(angle=(50, 0, 35), power=3, soft=1.0, color="#fff1dc"):
    d = bpy.data.lights.new("sun", "SUN")
    d.energy, d.angle, d.color = power, math.radians(soft), rgb(color)[:3]
    o = bpy.data.objects.new("sun", d)
    o.rotation_euler = [math.radians(a) for a in angle]
    bpy.context.collection.objects.link(o)
    return o


def reflector(at=(0, 0, 6), look=(0, 0, 0), size=6, bars=5, power=2.0, color="#fff6ea"):
    """Bright strips that only reflections can see. Polished metal, glass and glaze look flat without something to reflect."""
    m = glow(color, power)
    w = size / (bars * 2 - 1)
    out = []
    for i in range(bars):
        o = plane(w, size, mat=m)
        o.visible_camera = o.visible_diffuse = o.visible_shadow = False
        q = (Vector(look) - Vector(at)).to_track_quat("-Z", "Y")
        o.location = Vector(at) + q @ Vector((-size / 2 + w / 2 + 2 * w * i, 0, 0))
        o.rotation_euler = q.to_euler()
        out.append(o)
    return out


def window_light(at=(-9, -12, 12), look=(0, 0, 1), power=5, pane=.9, bars=.12, cols=4, rows=4, color="#ffe9cc"):
    """Low sun through a small-paned window that is never seen: only its shadow falls across the scene.
    The quickest way to make a render feel like a real room. Add a weak softbox for the shade."""
    way = (Vector(look) - Vector(at)).normalized()
    q = way.to_track_quat("-Z", "Y")
    sun_ = sun(power=power, soft=.7, color=color)
    sun_.rotation_euler = q.to_euler()
    w, h = cols * pane + (cols + 1) * bars, rows * pane + (rows + 1) * bars
    slats = [(-w / 2 + bars / 2 + i * (pane + bars), 0, bars, h) for i in range(cols + 1)] + [(0, -h / 2 + bars / 2 + i * (pane + bars), w, bars) for i in range(rows + 1)]
    slats += [(-w / 2 - 20, 0, 40, 80), (w / 2 + 20, 0, 40, 80), (0, h / 2 + 20, 80, 40), (0, -h / 2 - 20, 80, 40)]
    v, f = [], []
    for x, y, a, b in slats:
        n = len(v)
        v += [(x - a / 2, y - b / 2, 0), (x + a / 2, y - b / 2, 0), (x + a / 2, y + b / 2, 0), (x - a / 2, y + b / 2, 0)]
        f.append((n, n + 1, n + 2, n + 3))
    o = mesh("window", v, f)
    o.location, o.rotation_euler = at, q.to_euler()
    o.visible_camera = o.visible_glossy = o.visible_diffuse = False
    return o


def above(width=10, at=(0, 0), height=30):
    """Straight down on a bench or a table, with no perspective. Light it low from one side so everything casts a shadow."""
    return camera((*at, height), (*at, 0), ortho=width)


def camera(at=(2, -5, 2.4), look=(0, 0, .4), lens=70, fstop=None, focus=None, ortho=None, shift=(0, 0)):
    """lens 50 to 100 flatters objects; under 35 bends them. ortho=width gives a drawing-like view with no perspective."""
    d = bpy.data.cameras.new("cam")
    d.lens, d.shift_x, d.shift_y = lens, *shift
    d.sensor_fit = "HORIZONTAL"  # so a lens means the same in an upright picture
    if ortho:
        d.type, d.ortho_scale = "ORTHO", ortho
    if fstop:
        d.dof.use_dof, d.dof.aperture_fstop = True, fstop / 10  # units are 10 cm
        d.dof.focus_distance = (Vector(focus or look) - Vector(at)).length
    o = put(bpy.data.objects.new("cam", d), at, look)
    bpy.context.scene.camera = o
    return o


def shoot(path, samples=64, percent=100, exposure=0.0, crop=None):
    """crop=(left, top, right, bottom) in 0 to 1 renders that part only, at full size: to check a material, or to repair one area."""
    import os
    s = bpy.context.scene
    s.render.use_border = s.render.use_crop_to_border = bool(crop)
    if crop:
        s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = crop[0], crop[2], 1 - crop[3], 1 - crop[1]
    s.cycles.samples, s.render.resolution_percentage, s.view_settings.exposure = samples, percent, exposure
    s.render.filepath = os.path.abspath(path)
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.color_mode = "RGBA" if s.render.film_transparent else "RGB"
    bpy.ops.render.render(write_still=True)
    return path


def put(o, at, look):
    o.location = at
    o.rotation_euler = (Vector(look) - Vector(at)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.collection.objects.link(o)
    return o


# ---------- surfaces: every one has a little unevenness, because real ones do ----------
def material(name, color, rough=.5, metal=0.0, coat=0.0, bump=0.0, scale=40.0, detail=6.0, vary=.06, stretch=(1, 1, 1), transmission=0.0, sheen=0.0, subsurface=0.0, ior=1.45):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    t = m.node_tree
    b = next((n for n in t.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if b is None:
        b, out = t.nodes.new("ShaderNodeBsdfPrincipled"), t.nodes.new("ShaderNodeOutputMaterial")
        t.links.new(b.outputs[0], out.inputs[0])
    for k, v in {"Metallic": metal, "Roughness": rough, "Coat Weight": coat, "Transmission Weight": transmission, "Sheen Weight": sheen,
                 "Subsurface Weight": subsurface, "IOR": ior}.items():
        if k in b.inputs:
            b.inputs[k].default_value = v
    if subsurface and "Subsurface Radius" in b.inputs:
        b.inputs["Subsurface Radius"].default_value = (.1, .06, .04)
    co, mp, nz = (t.nodes.new(x) for x in ("ShaderNodeTexCoord", "ShaderNodeMapping", "ShaderNodeTexNoise"))
    mp.inputs["Scale"].default_value = stretch
    nz.inputs["Scale"].default_value, nz.inputs["Detail"].default_value = scale, detail
    t.links.new(co.outputs["Object"], mp.inputs[0])
    t.links.new(mp.outputs[0], nz.inputs["Vector"])
    fac = nz.outputs[0]
    # colour drifts a little lighter and darker
    ramp, c = t.nodes.new("ShaderNodeValToRGB"), rgb(color)
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[1].position = .3, .7
    ramp.color_ramp.elements[0].color = (*[x * (1 - vary) for x in c[:3]], 1)
    ramp.color_ramp.elements[1].color = (*[min(1, x * (1 + vary)) for x in c[:3]], 1)
    t.links.new(fac, ramp.inputs[0])
    t.links.new(ramp.outputs[0], b.inputs["Base Color"])
    # so does how it takes the light
    mr = t.nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = max(.02, rough - .08), min(1, rough + .08)
    t.links.new(fac, mr.inputs[0])
    t.links.new(mr.outputs[0], b.inputs["Roughness"])
    if bump:
        bp = t.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = min(1, bump), .02
        t.links.new(fac, bp.inputs["Height"])
        t.links.new(bp.outputs[0], b.inputs["Normal"])
    return m


def paper(color="#efe9dc", grain=.35): return material("paper", color, .85, bump=grain, scale=90, vary=.03)
def ceramic(color="#e9e5dc"): return material("ceramic", color, .28, coat=.5, bump=.06, scale=6, vary=.03, subsurface=.03)
def plastic(color="#d94f2b", rough=.42): return material("plastic", color, rough, bump=.12, scale=220, vary=.02)
def rubber(color="#22211f"): return material("rubber", color, .75, bump=.2, scale=160)
def painted(color="#2f5d50", rough=.35): return material("painted metal", color, rough, coat=.35, bump=.05, scale=30, vary=.04)
def metal(color="#b9b6ae", rough=.32, brushed=False): return material("metal", color, rough, metal=1, bump=.08 if brushed else .03, scale=60, stretch=(1, 40, 1) if brushed else (1, 1, 1))
def brass(rough=.28): return metal("#c79a4b", rough)
def wood(color="#a9754a", rough=.5): return material("wood", color, rough, bump=.25, scale=7, detail=12, vary=.32, stretch=(1, 14, 14))
def cloth(color="#7c2f2c"): return material("cloth", color, .95, bump=.9, scale=320, vary=.12, sheen=.4)
def leather(color="#6b3f25"): return material("leather", color, .5, bump=.6, scale=70, vary=.16, coat=.1)
def glass(color="#eef5f1", rough=.02): return material("glass", color, rough, transmission=1, vary=0)
def wax(color="#e9d9b0"): return material("wax", color, .45, subsurface=.3, bump=.08, scale=12, vary=.04)


def _bsdf(m):
    t = m.node_tree
    b = next(n for n in t.nodes if n.type == "BSDF_PRINCIPLED")
    return t, b, b.inputs["Base Color"].links[0].from_socket


def _node(t, kind, op=None, **values):
    n = t.nodes.new("ShaderNode" + kind)
    if op:
        n.operation = op
    for k, v in values.items():
        n.inputs[int(k[1:])].default_value = v
    return n


def _own_place(t):
    """Object coordinates moved by a random amount for each object, so no two share the same marks."""
    co, info, mul, add = _node(t, "TexCoord"), _node(t, "ObjectInfo"), _node(t, "Math", "MULTIPLY", _1=90), _node(t, "VectorMath", "ADD")
    t.links.new(info.outputs["Random"], mul.inputs[0])
    t.links.new(co.outputs["Object"], add.inputs[0])
    t.links.new(mul.outputs[0], add.inputs[1])
    return add.outputs[0]


def _blend(t, b, fac, old, second):
    mix = t.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    t.links.new(fac, mix.inputs[0])
    t.links.new(old, mix.inputs[6])
    mix.inputs[7].default_value = rgb(second)
    t.links.new(mix.outputs[2], b.inputs["Base Color"])


def worn(color="#9c1a14", under="#33211d", rough=.32, amount=.6, edge=.06):
    """Gloss paint rubbed through on its edges, where hands and boots go. `edge` is how far in the wear reaches."""
    m = material("worn paint", color, rough, coat=.45, bump=.1, scale=9, vary=.07)
    t, b, old = _bsdf(m)
    nz, bev, geo = _node(t, "TexNoise", _2=5, _3=9), _node(t, "Bevel", _0=edge), _node(t, "NewGeometry")
    dot, sub, mul = _node(t, "VectorMath", "DOT_PRODUCT"), _node(t, "Math", "SUBTRACT", _0=1), _node(t, "Math", "MULTIPLY_ADD", _1=5 * amount)
    ramp = _node(t, "ValToRGB")
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[1].position = .68, .695
    for a, z in ((_own_place(t), nz.inputs["Vector"]), (bev.outputs[0], dot.inputs[0]), (geo.outputs["Normal"], dot.inputs[1]), (dot.outputs["Value"], sub.inputs[1]),
                 (sub.outputs[0], mul.inputs[0]), (nz.outputs[0], mul.inputs[2]), (mul.outputs[0], ramp.inputs[0])):
        t.links.new(a, z)
    _blend(t, b, ramp.outputs[0], old, under)
    return m


def handled(color="#dfae52", stain="#4a2f12", rough=.24, amount=.2, scale=3):
    """Metal somebody has used: tarnish in patches, fingermarks in the shine. Brass #dfae52, steel #a9adb2, blued steel #2c4db0."""
    m = material("handled metal", color, rough, metal=1, bump=.05, scale=scale * 2.3, vary=.02)
    t, b, old = _bsdf(m)
    nz, ramp, mul = _node(t, "TexNoise", _2=scale, _3=9), _node(t, "ValToRGB"), _node(t, "Math", "MULTIPLY", _1=amount)
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[1].position = .4, .8
    t.links.new(_own_place(t), nz.inputs["Vector"])
    t.links.new(nz.outputs[0], ramp.inputs[0])
    t.links.new(ramp.outputs[0], mul.inputs[0])
    _blend(t, b, mul.outputs[0], old, stain)
    return m


def figured(colors=("#1f0f08", "#46230f", "#6a3a1d", "#8a5630"), along="y", polish=.55):
    """Wood with wandering figure and fine pores, dark to light. Turn `along` to the way that piece of wood was cut:
    a grain that runs straight through a joint or round a curve gives a render away."""
    m = material("figured wood", colors[1], .42, coat=polish, vary=0)
    t, b, _ = _bsdf(m)
    turn = {"y": (0, 0, 0), "x": (0, 0, math.pi / 2), "z": (math.pi / 2, 0, 0)}[along]
    rot = _node(t, "Mapping")
    rot.inputs["Rotation"].default_value = turn
    t.links.new(_own_place(t), rot.inputs[0])

    def grain(scale, st, detail):
        mp, n = _node(t, "Mapping"), _node(t, "TexNoise", _2=scale, _3=detail)
        mp.inputs["Scale"].default_value = st
        t.links.new(rot.outputs[0], mp.inputs[0])
        t.links.new(mp.outputs[0], n.inputs["Vector"])
        return n.outputs[0]

    def calc(op, x, y):
        n = _node(t, "Math", op)
        for i, v in enumerate((x, y)):
            if hasattr(v, "is_linked"):
                t.links.new(v, n.inputs[i])
            else:
                n.inputs[i].default_value = v
        return n.outputs[0]

    xyz = _node(t, "SeparateXYZ")
    t.links.new(rot.outputs[0], xyz.inputs[0])
    wander = calc("ADD", xyz.outputs[0], calc("MULTIPLY", grain(1.1, (1, .45, 1), 2), 1.5))
    band = calc("ADD", calc("MULTIPLY", calc("SINE", calc("MULTIPLY", wander, 19.0), 0.0), .5), .5)
    pores = grain(26, (3.2, .12, 3.2), 6)
    f = calc("ADD", calc("MULTIPLY", band, .13), calc("ADD", calc("MULTIPLY", pores, .55), calc("MULTIPLY", grain(1.3, (1.2, .3, 1.2), 5), .62)))
    ramp = _node(t, "ValToRGB")
    e = ramp.color_ramp.elements
    e[0].position, e[0].color, e[1].position, e[1].color = .36, rgb(colors[0]), .92, rgb(colors[3])
    for at, c in ((.53, colors[1]), (.74, colors[2])):
        e.new(at).color = rgb(c)
    t.links.new(f, ramp.inputs[0])
    t.links.new(ramp.outputs[0], b.inputs["Base Color"])
    return m


def glow(color="#ffffff", power=1.0):
    m = bpy.data.materials.new("glow")
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    e, o = t.nodes.new("ShaderNodeEmission"), t.nodes.new("ShaderNodeOutputMaterial")
    e.inputs[0].default_value, e.inputs[1].default_value = rgb(color), power
    t.links.new(e.outputs[0], o.inputs[0])
    return m


def printed(image, rough=.5, lit=0.0):
    """A picture as a surface: a real screenshot on a screen (lit=1), a label, a page. Put it on plane()."""
    m = material("printed", "#ffffff", rough, vary=0)
    t = m.node_tree
    b = next(n for n in t.nodes if n.type == "BSDF_PRINCIPLED")
    tex, uv = t.nodes.new("ShaderNodeTexImage"), t.nodes.new("ShaderNodeTexCoord")
    tex.image = bpy.data.images.load(__import__("os").path.abspath(image))
    t.links.new(uv.outputs["UV"], tex.inputs[0])
    t.links.new(tex.outputs[0], b.inputs["Base Color"])
    if lit:
        t.links.new(tex.outputs[0], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = lit
    return m


# ---------- forms ----------
def mesh(name, verts, faces, mat=None):
    d = bpy.data.meshes.new(name)
    d.from_pydata(verts, [], faces)
    d.update()
    o = bpy.data.objects.new(name, d)
    bpy.context.collection.objects.link(o)
    if mat:
        d.materials.append(mat)
    return o


def smooth(o, angle=40):
    for p in o.data.polygons:
        p.use_smooth = True
    try:
        o.data.set_sharp_from_angle(angle=math.radians(angle))
    except AttributeError:
        pass
    return o


def soften(o, r=.02, segments=4):
    """No real edge is perfectly sharp. This catches the thin line of light that makes a thing look solid."""
    b = o.modifiers.new("edge", "BEVEL")
    b.width, b.segments, b.limit_method = r, segments, "ANGLE"
    b.harden_normals = False
    return smooth(o)


def box(size=(1, 1, 1), at=(0, 0, 0), mat=None, r=.03, turn=(0, 0, 0)):
    """A block standing on `at`, with rounded edges."""
    x, y, z = (v / 2 for v in size)
    v = [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0), (-x, -y, 2 * z), (x, -y, 2 * z), (x, y, 2 * z), (-x, y, 2 * z)]
    o = mesh("box", v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat)
    o.location, o.rotation_euler = at, [math.radians(a) for a in turn]
    return soften(o, r) if r else o


def slab(outline, thick=.1, at=(0, 0, 0), mat=None, r=.02, turn=(0, 0, 0)):
    """Any flat outline [(x, y), …] given a thickness. Listed counter-clockwise."""
    n = len(outline)
    v = [(x, y, 0) for x, y in outline] + [(x, y, thick) for x, y in outline]
    o = mesh("slab", v, [tuple(reversed(range(n))), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], mat)
    o.location, o.rotation_euler = at, [math.radians(a) for a in turn]
    return soften(o, r) if r else o


def circle(r, n=72, x=0, y=0):
    return [(x + r * math.cos(2 * math.pi * i / n), y + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def gear(r, teeth, depth=.02):
    """Outline of a toothed wheel, for slab() or pierced()."""
    out = []
    for i in range(teeth):
        for k, d in ((0, 0), (.22, 1), (.5, 1), (.72, 0)):
            a = 2 * math.pi * (i + k) / teeth
            out.append(((r - depth + depth * d) * math.cos(a), (r - depth + depth * d) * math.sin(a)))
    return out


def pierced(outline, holes=(), thick=.05, at=(0, 0, 0), mat=None, r=.004, turn=(0, 0, 0)):
    """A flat part with holes in it: pierced([(x, y), …], [circle(.1), …]). Plates, wheels with spokes, keyholes."""
    c = bpy.data.curves.new("pierced", "CURVE")
    c.dimensions, c.fill_mode = "2D", "BOTH"
    c.extrude, c.bevel_depth, c.bevel_resolution, c.offset = max(.0005, thick / 2 - r), r, 2, -r
    for loop in (outline, *holes):
        s = c.splines.new("POLY")
        s.points.add(len(loop) - 1)
        for p, q in zip(s.points, loop):
            p.co = (q[0], q[1], 0, 1)
        s.use_cyclic_u = True
    o = bpy.data.objects.new("pierced", c)
    bpy.context.collection.objects.link(o)
    if mat:
        c.materials.append(mat)
    o.location, o.rotation_euler = (at[0], at[1], at[2] + thick / 2), [math.radians(a) for a in turn]
    return o


def rounded(w, h, r, steps=10):
    """Outline of a rounded rectangle, for slab()."""
    out = []
    for cx, cy, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        out += [(cx + r * math.cos(math.radians(a0 + 90 * i / steps)), cy + r * math.sin(math.radians(a0 + 90 * i / steps))) for i in range(steps + 1)]
    return out


def flowing(points, steps=8, corners=()):
    """Turn a few points into a smooth line. `corners` are the indexes that stay sharp."""
    out = []
    for i in range(len(points) - 1):
        a, b = points[i], points[i + 1]
        p = a if i == 0 or i in corners else points[i - 1]
        q = b if i + 2 >= len(points) or i + 1 in corners else points[i + 2]
        for k in range(steps):
            t = k / steps
            out.append(tuple(.5 * (2 * a[d] + (b[d] - p[d]) * t + (2 * p[d] - 5 * a[d] + 4 * b[d] - q[d]) * t * t + (3 * a[d] - p[d] - 3 * b[d] + q[d]) * t ** 3) for d in range(len(a))))
    return out + [tuple(points[-1])]


def lathe(profile, mat=None, at=(0, 0, 0), steps=96, r=0, wobble=0.0, turn=(0, 0, 0)):
    """Spin a profile [(radius, height), …] around the upright axis: cups, bottles, knobs, lamps.
    Pass flowing(points) for curves. wobble=.01 looks thrown by hand."""
    v, f, n = [], [], len(profile)
    ph = [RND.uniform(0, 6.28) for _ in range(3)]
    for i in range(steps):
        a = 2 * math.pi * i / steps
        for x, z in profile:
            k = 1 + wobble * (math.sin(2 * a + ph[0] + z * 3) + .5 * math.sin(3 * a + ph[1] + z * 7))
            v.append((x * k * math.cos(a), x * k * math.sin(a), z))
    for i in range(steps):
        j = (i + 1) % steps
        for k in range(n - 1):
            f.append((i * n + k, j * n + k, j * n + k + 1, i * n + k + 1))
    o = mesh("lathe", v, f, mat)
    m = o.modifiers.new("weld", "WELD")
    m.merge_threshold = 1e-5
    o.location, o.rotation_euler = at, [math.radians(a) for a in turn]
    if r:
        soften(o, r)
    return smooth(o, 50)


def tube(points, radius=.03, mat=None, closed=False, taper=None):
    """A cable, handle, wire or stroke through the points."""
    c = bpy.data.curves.new("tube", "CURVE")
    c.dimensions, c.bevel_depth, c.bevel_resolution, c.resolution_u, c.use_fill_caps = "3D", radius, 8, 16, True
    s = c.splines.new("BEZIER")
    s.bezier_points.add(len(points) - 1)
    for i, (p, q) in enumerate(zip(s.bezier_points, points)):
        p.co, p.handle_left_type, p.handle_right_type = q, "AUTO", "AUTO"
        if taper:
            p.radius = taper[i]
    s.use_cyclic_u = closed
    o = bpy.data.objects.new("tube", c)
    bpy.context.collection.objects.link(o)
    if mat:
        c.materials.append(mat)
    return o


def plane(w, h, at=(0, 0, 0), mat=None, turn=(0, 0, 0)):
    """A flat sheet facing up, with the picture the right way round. Lift it .001 off whatever it lies on."""
    o = mesh("plane", [(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [(0, 1, 2, 3)], mat)
    uv = o.data.uv_layers.new()
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        uv.data[i].uv = c
    o.location, o.rotation_euler = at, [math.radians(a) for a in turn]
    return o


def sheet(w, h, at=(0, 0, 0), mat=None, turn=(0, 0, 0), curl=.05, waves=1.0, n=40):
    """A sheet of paper that isn't perfectly flat: corners lift, the middle breathes."""
    ph = [RND.uniform(0, 6.28) for _ in range(4)]
    v = []
    for j in range(n + 1):
        for i in range(n + 1):
            u, t = i / n, j / n
            z = curl * (abs(2 * u - 1) ** 3 * abs(2 * t - 1) ** 2 * (1 + math.sin(ph[0] + 3 * u)) + .12 * waves * (1 + math.sin(ph[1] + 5 * u + 2 * t) * math.sin(ph[2] + 4 * t)))
            v.append(((u - .5) * w, (t - .5) * h, z))
    o = mesh("sheet", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], mat)
    uv = o.data.uv_layers.new()
    for p in o.data.polygons:
        for k in p.loop_indices:
            vi = o.data.loops[k].vertex_index
            uv.data[k].uv = ((vi % (n + 1)) / n, (vi // (n + 1)) / n)
    o.location, o.rotation_euler = at, [math.radians(a) for a in turn]
    return smooth(o, 180)


def words(text, size=.3, at=(0, 0, 0), mat=None, font=None, thick=.01, turn=(0, 0, 0), align="CENTER", r=.002, spacing=1.0):
    """Lettering with a body. Pass a .ttf or .otf that the page also uses."""
    c = bpy.data.curves.new("words", "FONT")
    c.body, c.size, c.extrude, c.align_x, c.align_y, c.bevel_depth, c.space_character = text, size, thick, align, "CENTER", r, spacing
    if font:
        c.font = bpy.data.fonts.load(__import__("os").path.abspath(font))
    o = bpy.data.objects.new("words", c)
    o.location, o.rotation_euler = at, [math.radians(a) for a in turn]
    bpy.context.collection.objects.link(o)
    if mat:
        c.materials.append(mat)
    return o


def jitter(o, move=.01, turn=2.0):
    """Things people put down are never perfectly straight."""
    o.location.x += RND.uniform(-move, move)
    o.location.y += RND.uniform(-move, move)
    o.rotation_euler.z += math.radians(RND.uniform(-turn, turn))
    return o


def join(objects, name="group"):
    """Parent several objects to one handle, so they move and turn together."""
    e = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(e)
    for o in objects:
        o.parent = e
    return e
