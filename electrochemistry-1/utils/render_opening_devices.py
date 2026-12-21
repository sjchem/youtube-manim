"""Bake the electrical prop models. Requires ModernGL with EGL, NumPy and Pillow.

Run from the episode directory with `python -m utils.render_opening_devices`.
Manim uses the resulting RGBA plates without a GPU or any baking dependencies.
"""

from pathlib import Path

import moderngl
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).resolve().parents[1] / "assets/images/opening"
SIZE = 1160
TAU = 2 * np.pi

VERTEX = """
#version 330
uniform mat3 camera;
uniform vec3 target, viewport;
in vec3 position, normal;
in vec2 uv;
out vec3 N, P;
out vec2 texcoord;
void main() {
    P = position;
    N = normal;
    texcoord = uv;
    vec3 p = camera * (position - target);
    gl_Position = vec4(p.xy * viewport.xy, -p.z * viewport.z, 1.0);
}
"""
FRAGMENT = """
#version 330
uniform vec3 albedo, eye;
uniform float metal, gloss, energy;
uniform int material;
uniform sampler2D screen;
in vec3 N, P;
in vec2 texcoord;
out vec4 out_color;

float area(vec3 dir, vec3 n, float spread) {
    return exp((dot(n, normalize(dir)) - 1.0) * spread);
}
void main() {
    vec3 n = normalize(N);
    vec3 v = normalize(eye);
    vec3 r = reflect(-v, n);
    float facing = max(dot(n,v), 0.0);
    float edge = pow(1.0 - facing, 4.0);
    float key = max(dot(n, normalize(vec3(-3,6,5))), 0.0);
    float fill = max(dot(n, normalize(vec3(5,2,-4))), 0.0);
    float strip = exp(-40.0 * pow(r.y - 0.61, 2.0)) *
                  smoothstep(-0.2,0.6,dot(normalize(r.xz), normalize(vec2(-0.7,1.0))));
    vec3 studio = vec3(1.0,0.92,0.81) * (area(vec3(-3,6,5),r,gloss) + 0.34*strip)
                  + vec3(0.42,0.66,1.0)*area(vec3(5,2,-4),r,gloss*0.52)*0.82
                  + vec3(0.69,0.82,1.0)*area(vec3(2,-1,6),r,gloss*0.85)*0.30;
    vec3 light = albedo*(0.21 + 0.74*key + 0.30*fill);
    light += studio * mix(vec3(0.26),sqrt(albedo)*0.83,metal);
    light += vec3(0.21,0.32,0.43)*edge*0.23;
    light += energy*albedo;
    float alpha = 1.0;
    if (material == 1) {
        vec3 pixels = texture(screen,texcoord).rgb;
        light = vec3(0.004,0.008,0.013) + pixels*pixels*energy + studio*0.075;
    }
    if (material == 2) {
        light = vec3(0.29,0.52,0.68)*(0.12 + edge*0.54) + studio*0.63
                + vec3(1.0,0.54,0.14)*energy*(0.17+edge*0.12);
        alpha = min(0.87, 0.038 + 0.58*edge + length(studio)*0.42 + energy*0.13);
    }
    out_color = vec4(pow(clamp(light,0.0,1.0), vec3(0.57)), alpha);
}
"""


def unit(v):
    v = np.asarray(v, dtype=float)
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-8)


def rgb(code):
    return tuple(int(code[i:i+2], 16) / 255 for i in (0, 2, 4))


class Studio:
    def __init__(self):
        self.ctx = moderngl.create_standalone_context(backend="egl")
        self.ctx.enable(moderngl.DEPTH_TEST | moderngl.BLEND)
        self.ctx.blend_func = (
            moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA,
            moderngl.ONE, moderngl.ONE_MINUS_SRC_ALPHA,
        )
        self.program = self.ctx.program(vertex_shader=VERTEX, fragment_shader=FRAGMENT)
        self.frame = self.ctx.simple_framebuffer((SIZE, SIZE), components=4)
        self.multisampled = self.ctx.simple_framebuffer((SIZE, SIZE), components=4, samples=4)
        self.multisampled.use()
        self.make_screen()

    def make_screen(self, charging=False):
        y, x = np.mgrid[0:768, 0:384] / np.array([768, 384])[:, None, None]
        ridge = np.exp(-((y - 0.48 - 0.22 * np.sin(x * 3.9 + y * 1.4)) / 0.19) ** 2)
        glow = np.exp(-((x - 0.74) ** 2 * 5 + (y - 0.72) ** 2 * 9))
        pixels = np.dstack((9 + 119 * glow * ridge, 21 + 99 * ridge, 42 + 141 * ridge))
        screen = Image.fromarray(pixels.astype("uint8"))
        draw = ImageDraw.Draw(screen)
        draw.rounded_rectangle((131, 730, 253, 737), radius=3, fill="#CADAE8")
        # A compact bezel camera and status marks anchor the abstract wallpaper.
        draw.rounded_rectangle((149, 21, 235, 44), radius=12, fill="#040709")
        draw.ellipse((216, 27, 225, 36), fill="#263544")
        draw.rounded_rectangle((323, 28, 347, 39), radius=2, outline="#C9D8E3", width=2)
        draw.rectangle((327, 31, 342, 36), fill="#C9D8E3")
        if charging:
            draw.rounded_rectangle((94, 291, 285, 391), radius=15, outline="#C3E5D2", width=6)
            draw.rounded_rectangle((285, 322, 300, 360), radius=5, fill="#C3E5D2")
            draw.rounded_rectangle((105, 302, 169, 380), radius=6, fill="#6ADE93")
            draw.polygon([(200, 307), (178, 347), (195, 347), (188, 375),
                          (219, 335), (200, 335)], fill="#BFFBD1")
        self.tex = self.ctx.texture(screen.size, 3, screen.transpose(Image.Transpose.FLIP_TOP_BOTTOM).tobytes())
        self.tex.build_mipmaps()
        self.tex.use(0)

    def camera(self, eye, target, span):
        forward = unit(eye)
        right = unit(np.cross((0, 1, 0), forward))
        self.view = np.array([right, np.cross(forward, right), forward])
        self.target, self.span = np.array(target), span
        self.program["camera"].write(self.view.T.astype("f4").tobytes())
        self.program["eye"].value = tuple(forward)
        self.program["target"].value = target
        self.program["viewport"].value = (2/span, 2/span, 0.07)
        self.multisampled.use()
        self.multisampled.clear(0, 0, 0, 0)

    def mesh(self, rings, color, *, metal=0.25, gloss=27., energy=0., material=0, caps=True, uv=None):
        """Draw a connected row of cross-sections with smooth normals."""
        rings = np.asarray(rings)
        count, sides, _ = rings.shape
        verts = rings.reshape(-1, 3)
        low = np.arange((count - 1)*sides)
        nxt = low + 1
        nxt[sides-1::sides] -= sides
        faces = np.vstack((np.c_[low, nxt, low + sides], np.c_[nxt, nxt + sides, low + sides]))
        if caps:
            faces = np.vstack((faces, [[0, k+1, k] for k in range(1, sides-1)],
                               [[len(verts)-sides, len(verts)-sides+k, len(verts)-sides+k+1]
                                for k in range(1, sides-1)]))
        a, b, c = verts[faces].transpose((1, 0, 2))
        normals = np.cross(b-a, c-a)
        outward = (a + b + c)/3 - verts.mean(axis=0)
        if (normals * outward).sum() < 0:
            faces = faces[:, ::-1]
            normals = -normals
        smoothed = np.zeros_like(verts)
        for corner in faces.T:
            np.add.at(smoothed, corner, normals)
        uv = np.zeros((len(verts), 2)) if uv is None else uv
        self.draw(verts, unit(smoothed), uv, faces, color, metal, gloss, energy, material)

    def draw(self, vertices, normals, uv, faces, color, metal, gloss, energy, material):
        program = self.program
        program["albedo"].value = rgb(color)
        program["metal"].value = metal
        program["gloss"].value = gloss
        program["energy"].value = energy
        program["material"].value = material
        data = np.column_stack((vertices, normals, uv)).astype("f4")
        buf = self.ctx.buffer(data.tobytes())
        index = self.ctx.buffer(np.asarray(faces, dtype="i4").tobytes())
        vao = self.ctx.vertex_array(program, [(buf, "3f 3f 2f", "position", "normal", "uv")], index)
        vao.render()
        vao.release()
        index.release()
        buf.release()

    def rounded(self, profile):
        """A bevel profile of (z, half-width, half-height, corner radius)."""
        angle = np.linspace(0, TAU, 64, endpoint=False) + 0.0001
        u, v = np.cos(angle), np.sin(angle)
        return np.array([np.c_[np.sign(u)*(w-r)+r*u, np.sign(v)*(h-r)+r*v, np.full(len(u), z)]
                         for z, w, h, r in profile])

    def lathe(self, profile, color, *, axis=2, at=(0, 0, 0), **kwargs):
        angle = np.linspace(0, TAU, 96, endpoint=False)
        rings = np.array([np.c_[r*np.cos(angle), r*np.sin(angle), np.full(len(angle), z)] for z, r in profile])
        self.mesh(np.roll(rings, axis-2, axis=2) + at, color, **kwargs)

    def polygon(self, v, color, *, normal=None, uv=None, metal=0.25, gloss=28., energy=0., material=0):
        v = np.asarray(v)
        n = unit(np.cross(v[1]-v[0], v[2]-v[0])) if normal is None else unit(normal)
        if np.dot(n, self.view[2]) < 0:
            n = -n
        self.draw(v, np.tile(n, (len(v), 1)), np.zeros((len(v), 2)) if uv is None else uv,
                  [[0,k,k+1] for k in range(1, len(v)-1)], color, metal, gloss, energy, material)

    def project(self, point):
        v = self.view @ (point - self.target)
        return (np.array([v[0], -v[1]]) / self.span + 0.5) * SIZE

    def plate(self):
        self.ctx.copy_framebuffer(self.frame, self.multisampled)
        data = np.frombuffer(self.frame.read(components=4, alignment=1), dtype=np.uint8)
        pixels = data.reshape(SIZE, SIZE, 4)[::-1].astype(float)
        pixels[:, :, :3] *= 255 / np.maximum(pixels[:, :, 3:4], 1)
        return Image.fromarray(pixels.clip(0, 255).astype("uint8"))

    def glow(self, point, radius, color, peak):
        px, py = self.project(point)
        y, x = np.ogrid[:SIZE, :SIZE]
        d = ((x-px)**2 +(y-py)**2) / (radius*SIZE/self.span)**2
        image = Image.new("RGBA", (SIZE, SIZE), (*color, 0))
        image.putalpha(Image.fromarray((255*peak*np.exp(-d*2)).astype("uint8")))
        return image


def phone(s, on):
    s.camera((3.0, 1.55, 7.5), (0, 0, 0), 2.94)
    s.mesh(s.rounded([(-0.11,.547,1.205,.122),(-0.088,.588,1.249,.155),(.074,.588,1.249,.155),
                      (.105,.565,1.225,.14)]), "56697A", metal=.88)
    bezel = s.rounded([(.109,.561,1.221,.133)])[0]
    s.polygon(bezel, "0A111A", normal=(0,0,1))
    glass = s.rounded([(.113,.522,1.174,.116)])[0]
    uv = glass[:, :2]/(1.044, 2.348) + .5
    s.polygon(glass, "101925", normal=(0,0,1), uv=uv, energy=0.96 if on else 0.0, material=1)
    s.lathe([(.114,.038),(.119,.038),(.124,.032)], "080B0E", at=(0.,1.084,0), metal=.6)
    s.lathe([(.124,.015),(.128,.012)], "273849", at=(0.,1.084,0), metal=.6)
    s.mesh(s.rounded([(-.040,.038,.157,.028),(.033,.035,.159,.024)]) + (.568,.48,0),
           "8294A3", metal=.84)
    s.mesh(s.rounded([(-.037,.034,.093,.025),(.032,.030,.095,.023)]) + (.569,.035,0),
           "8294A3", metal=.84)
    return s.plate()


def vehicle(s, on):
    s.camera((7.6, 3.45, 7.2), (0, .72, 0), 4.98)
    length = [-2.26,-2.16,-1.96,-1.76,-1.52,-1.27,-1.03,-.57,0,.49,.9,1.19,1.42,1.66,1.9,2.1,2.22,2.24]
    arch = [max((max(0., .49**2-(z-w)**2))**.5 for w in (-1.46, 1.40)) for z in length]
    width = [.67,.87,.96,1.02,1.044,1.039,1.00,.97,.966,.98,1.,1.035,1.048,1.032,1.0,.925,.81,.65]
    hood = [.70,.84,.96,1.006,1.005,.982,.951,.948,.941,.931,.925,.900,.866,.823,.765,.689,.582,.48]
    rings = []
    for z, r, w, top in zip(length, arch, width, hood):
        outline = [(0.00,.225),(.73,.235),(.95,.255+r*.96),(1.00,.36+r*.84),
                   (1.01,top-.12),(.965,top-.041),(.82,top),(.53,top+.011),(0.,top+.019)]
        outline += [(-x,y) for x,y in outline[-2:0:-1]]
        rings.append([(w*x,y,z) for x,y in outline])
    s.mesh(rings, "467483", metal=.78, gloss=48.)
    # Continuous fastback glass, flanked by painted roof trim.
    canopy = [(-1.85,.78,.96,.981),(-1.62,.80,.97,1.025),(-1.28,.79,.96,1.22),
              (-.89,.77,.95,1.40),(-.56,.76,.944,1.49),(-.18,.755,.938,1.52),
              (.22,.757,.931,1.492),(.52,.778,.93,1.35),(.77,.803,.928,1.18),(1.04,.824,.926,.949)]
    def glass_ring(z, w, base, top):
        return [(0,base,z),(w,base,z),(.987*w,base+.04,z),(.86*w,top-.04,z),
                (.70*w,top-.01,z),(0,top,z),(-.70*w,top-.01,z),(-.86*w,top-.04,z),
                (-.987*w,base+.04,z),(-w,base,z)]
    s.mesh([glass_ring(*row) for row in canopy], "12202D", metal=.50, gloss=18.)
    for sign in (-1,1):
        for z, w, base, top in canopy[1:-1]:
            if z not in (-.89,.52):
                continue
            s.polygon([(sign*.996*w,base+.029,z-.026),(sign*.87*w,top-.04,z-.026),
                       (sign*.872*w,top-.04,z+.019),(sign*1.003*w,base+.029,z+.019)],
                      "182530", normal=(sign,0,0), gloss=44.)
        belt = [[(sign*.998*w, b+.013,z),(sign*.998*w,b+.034,z),
                 (sign*.99*w,b+.043,z),(sign*.99*w,b+.019,z)] for z,w,b,t in canopy]
        s.mesh(belt, "627A83", metal=.84)
        for z in (-1.46,1.40):
            tire = [(.79,.33),(.81,.395),(.853,.443),(.912,.448),(.997,.447),
                    (1.04,.425),(1.061,.382),(1.068,.339),(1.037,.314)]
            s.lathe([(sign*d,r) for d,r in tire], "13171C", axis=0, at=(0,.441,z),
                    metal=.01, gloss=17., caps=False)
            rim = [(sign*d,r) for d,r in [(1.032,.294),(1.051,.335),(1.067,.337),(1.072,.314),
                                            (1.045,.289),(1.041,.12)]]
            s.lathe(rim, "8396A4", axis=0, at=(0,.441,z), metal=.92, caps=False)
            s.lathe([(sign*1.043,.288),(sign*1.046,.01)], "232C36", axis=0, at=(0,.441,z), metal=.52)
            for theta in np.arange(10)*TAU/10:
                poly = []
                for radius, turn in ((.079,-.26),(.30,-.10),(.306,.07),(.079,.24)):
                    poly.append((sign*1.064,.441 + radius*np.cos(theta+turn),z + radius*np.sin(theta+turn)))
                s.polygon(poly, "97A6B0", normal=(sign,0,0), metal=.7)
            s.lathe([(sign*1.060,.064),(sign*1.081,.059),(sign*1.086,.041)], "687F89",
                    axis=0, at=(0,.441,z), metal=.88)
        for z, x in ((-.62,.985),(.34,1.001)):
            handle = [(sign*x,.861,z-.115),(sign*x,.864,z+.06),(sign*x,.848,z+.07),
                      (sign*x,.844,z-.11)]
            s.polygon(handle, "2D4957", normal=(sign,0,0), metal=.76)
        s.mesh(s.rounded([(.57,.102,.056,.043),(.65,.135,.064,.043),(.72,.098,.047,.034)])
               + (sign*.915,.98,0), "263D4C", metal=.55)
        lens = [(sign*.994,.714,1.873),(sign*.902,.69,2.119),(sign*.72,.65,2.201),
                (sign*.47,.65,2.219),(sign*.49,.605,2.227),(sign*.79,.604,2.22),
                (sign*.94,.641,2.105),(sign*1.004,.666,1.917)]
        s.polygon(lens, "273941", normal=(sign*.35,.46,.8), metal=.65)
        led = [(x,y+.008,z+.012) for x,y,z in lens[:4]] + [(x,y-.017,z+.012) for x,y,z in lens[3::-1]]
        s.polygon(led, "A5D4E7" if on else "637C86", normal=(sign*.35,.46,.8), energy=1.8 if on else 0.)
    s.polygon([(-.67,.42,2.255),(.67,.42,2.255),(.56,.321,2.256),(-.56,.321,2.256)],
              "101A23", normal=(0,0,1))
    s.polygon([(-.44,.417,2.258),(.44,.417,2.258),(.43,.405,2.258),(-.43,.405,2.258)],
              "627A84", normal=(0,0,1), metal=.88)
    plate = s.plate()
    if on:
        for x in (-.72,.72):
            plate = Image.alpha_composite(plate,s.glow(np.array([x,.66,2.21]), .27, (177,222,255), .36))
    return plate


def flashlight(s, on):
    s.camera((-7.9,2.7,5.3), (0,0,.33), 4.74)
    s.lathe([(-1.52,.245),(-1.48,.291),(-1.34,.291),(-1.31,.256),(.43,.256),
             (.53,.268),(.68,.313),(.93,.449),(1.13,.461),(1.24,.447),(1.29,.425)],
            "37444D", metal=.68)
    for z in np.linspace(-1.16,.22,22):
        s.lathe([(z-.027,.255),(z-.012,.272),(z+.012,.272),(z+.027,.255)],
                "28343E", metal=.53, caps=False)
    for z, r in ((-1.42,.299),(.455,.275),(1.123,.463),(1.237,.457)):
        s.lathe([(z-.027,r-.014),(z-.018,r),(z+.018,r),(z+.028,r-.015)],
                "7B8C99", metal=.85, caps=False)
    s.lathe([(1.31,.435),(1.331,.410),(1.316,.390),(1.24,.351),(1.09,.24),(1.065,.104)],
            "93A8B3", metal=.93, gloss=15., caps=False)
    s.lathe([(1.25,.285),(1.295,.365),(1.304,.37)], "6B8C99", metal=.76, gloss=21., caps=False)
    s.lathe([(1.306,.374),(1.307,.340),(1.309,.27),(1.311,.003)],
            "C2E8F4" if on else "536E79", metal=.42, energy=1.6 if on else 0.)
    s.lathe([(1.315,.12),(1.32,.081)], "F1F9FF" if on else "778E95", energy=1.7 if on else 0.)
    s.lathe([(.233,.115),(.272,.111),(.289,.09)], "171E25", axis=1, at=(0,0,.66), metal=.14)
    plate = s.plate()
    if not on:
        return plate
    start, stop = s.project(np.array([0,0,1.31])), s.project(np.array([0,0,3.55]))
    delta = stop - start
    y,x = np.ogrid[:SIZE,:SIZE]
    u = ((x-start[0])*delta[0]+(y-start[1])*delta[1]) / (delta @ delta)
    v = ((x-start[0])*delta[1]-(y-start[1])*delta[0]) / np.linalg.norm(delta)
    alpha = .30*np.exp(-2.2*(v/(32+np.maximum(0,u)*184))**2)*np.clip(1-u,0,1)**1.4
    alpha *= np.clip(u*16+.16,0,1)
    beam = Image.new("RGBA", (SIZE,SIZE), (171,220,250,0))
    beam.putalpha(Image.fromarray((alpha*255).astype("uint8")).filter(ImageFilter.GaussianBlur(2)))
    lit = Image.alpha_composite(beam,plate)
    return Image.alpha_composite(lit,s.glow(np.array([0,0,1.30]), .44, (185,229,255), .23))


def electric_motor(s, angle):
    s.camera((5.5, 2.35, 7.4), (0, 0, -.02), 3.8)
    # A ribbed aluminium housing, mounting flange, and end cap.
    s.lathe([(-1.04,.46),(-.98,.54),(-.89,.59),(.30,.59),(.39,.55),(.45,.51)],
            "506B81", metal=.84, gloss=32.)
    for z in np.linspace(-.75, .19, 9):
        s.lathe([(z-.027,.585),(z-.014,.624),(z+.014,.624),(z+.027,.585)],
                "5E788D", metal=.82, caps=False)
    s.lathe([(.28,.586),(.31,.622),(.39,.62),(.428,.595),(.436,.54),(.449,.491),(.45,.03)],
            "9CAFB9", metal=.92, gloss=33.)
    s.lathe([(.452,.208),(.47,.208),(.485,.174),(.49,.16),(.496,.014)], "283843", metal=.83)
    for t in (np.pi/4, 3*np.pi/4, 5*np.pi/4, 7*np.pi/4):
        x, y = .482*np.cos(t), .482*np.sin(t)
        s.lathe([(.452,.054),(.465,.054),(.48,.043),(.485,.02)], "677D89",
                at=(x,y,0), metal=.94)
    # Power terminals and the steel shaft between the end cap and the impeller.
    s.mesh(s.rounded([(-.69,.195,.134,.039),(-.38,.211,.147,.044),(-.32,.179,.124,.038)])
           + (0,.61,0), "263642", metal=.45)
    for x, color in ((-.105,"A4493B"),(.105,"233544")):
        s.lathe([(.716,.057),(.815,.056),(.84,.043)], color, axis=1, at=(x,0,-.52), metal=.19)
    s.lathe([(.485,.082),(.85,.082),(.87,.067)], "748590", metal=.91)
    s.lathe([(.78,.15),(.81,.184),(.96,.184),(.998,.152),(1.004,.11),(1.008,.01)],
            "465964", metal=.91)
    blade = np.array([(.13,-.045),(.31,-.103),(.60,-.213),(.72,-.16),(.75,-.047),
                      (.68,.057),(.39,.109),(.17,.057)])
    for phase in angle + np.arange(3) * TAU / 3:
        c, q = np.cos(phase), np.sin(phase)
        xy = blade @ np.array([[c,q],[-q,c]])
        twist = blade[:, 0] * .12
        s.mesh([np.column_stack((xy * .97, .878 + twist)),
                np.column_stack((xy, .891 + twist)),
                np.column_stack((xy * .97, .922 + twist))],
               "7E9AAA", metal=.87, gloss=35.)
    return s.plate()


def bake_motor(s):
    columns, rows = 4, 3
    crop = (190, 275, 972, 888)
    width, height = crop[2] - crop[0], crop[3] - crop[1]
    atlas = Image.new("RGBA", (columns * width, rows * height))
    for frame in range(columns * rows):
        angle = TAU * frame / (3 * columns * rows)
        tile = electric_motor(s, angle).crop(crop)
        atlas.paste(tile, (frame % columns * width, frame // columns * height))
    atlas.save(OUT / "motor.png", optimize=True)


def bulb(s, on):
    s.camera((.75,1.8,7.0), (0,.51,0), 2.10)
    s.lathe([(-.08,.099),(-.047,.133),(.05,.147),(.28,.147),(.33,.16)],
            "A1ACB2", axis=1, metal=.89)
    for y in np.linspace(.016,.273,7):
        s.lathe([(y-.018,.147),(y-.008,.163),(y+.006,.163),(y+.019,.146)],
                "ADBCC4", axis=1, metal=.9, caps=False)
    s.lathe([(-.111,.087),(-.079,.106),(-.058,.114)], "2D3234", axis=1, metal=.25)
    s.lathe([(-.119,.053),(-.102,.067)], "C4AB6B", axis=1, metal=.85)
    s.lathe([(.28,.079),(.38,.063),(.56,.027)], "7A969A", axis=1, metal=.22)
    for x in (-.10,.10):
        s.mesh(s.rounded([(-.008,.008,.155,.004),(.008,.008,.155,.004)]) + (x,.525,0),
               "B1A28D", metal=.77)
    turns = np.linspace(0, 12*TAU, 288)
    t = np.linspace(-.104,.104,len(turns))
    coil = np.column_stack((t, .680 + .013*np.sin(turns), .013*np.cos(turns)))
    tangent = unit(np.gradient(coil, axis=0))
    radial = unit(np.cross(tangent, (1,0,0)))
    cross = np.cross(tangent, radial)
    arc = np.linspace(0, TAU, 10, endpoint=False)
    tube = coil[:,None,:] + .0034 * (radial[:,None,:]*np.cos(arc)[None,:,None]
                                      + cross[:,None,:]*np.sin(arc)[None,:,None])
    s.mesh(tube, "FFE09D" if on else "AD8458", metal=.62, energy=1.8 if on else 0.)
    # Draw the front of the glass shell last so its reflection stays over the filament.
    profile = [(.294,.142),(.363,.153),(.452,.197),(.543,.268),(.63,.316),(.73,.336),
               (.84,.329),(.94,.282),(1.014,.210),(1.059,.124),(1.078,.045),(1.08,.001)]
    s.ctx.enable(moderngl.CULL_FACE)
    s.lathe(profile, "6C9FAF", axis=1, material=2, energy=.87 if on else 0., caps=False, gloss=21.)
    s.ctx.disable(moderngl.CULL_FACE)
    plate = s.plate()
    if on:
        hot = s.glow(np.array([0,.69,0]), .58, (254,170,53), .26)
        detail = s.glow(np.array([0,.68,0]), .23, (255,205,114), .44)
        plate = Image.alpha_composite(Image.alpha_composite(hot,plate),detail)
    return plate


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    s = Studio()
    for name, model, crop in [
        ("phone", phone, (300, 41, 860, 1127)),
        ("car", vehicle, (68, 238, 1092, 959)),
        ("flashlight", flashlight, (110, 308, 1160, 866)),
        ("bulb", bulb, (200, 187, 960, 1002)),
    ]:
        for on in (False, True):
            plate = model(s,on)
            plate.crop(crop).save(OUT / f"{name}-{'on' if on else 'off'}.png", optimize=True)

    s.make_screen(charging=True)
    phone(s, True).crop((300, 41, 860, 1127)).save(OUT / "charging-phone-on.png", optimize=True)
    bake_motor(s)


if __name__ == "__main__":
    main()
