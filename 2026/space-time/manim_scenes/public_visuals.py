"""The public film's 24 picture-led sequences.

World coordinates remain three-dimensional until Stage projects each frame.
Short orbit/ray pieces sort independently around spheres. Caption and note
bands are fixed in screen space; the camera never carries labels offscreen.
Models are qualitative unless explicitly stated, with exaggerations labelled.
"""
from __future__ import annotations

from manim_scenes.common import *
from manim_scenes.spacetime import (ClockLattice, Starfield, clock_face, orbit_ring,
                                    sphere_mesh, sphere_arc, Inspiral)
from manim_scenes.celestial import TexturedGlobe, split_trail, sample_path
from manim_scenes.depth_occlusion import SphereFrontLayer, supported_height
from narration import SCRIPT as PUBLIC_SCRIPT, DURATIONS

VISUAL_DESCRIPTIONS = {}
BUILDERS = {}


def sequence(key, description):
    def register(func):
        BUILDERS[key] = func
        VISUAL_DESCRIPTIONS[key] = description
        return func
    return register


class Shot:
    """One coherent composition with six narration-synchronous state changes."""
    def __init__(self, scene, *, at=UP*.35, zoom=1., yaw=.25, pitch=.3):
        self.scene = scene
        self.stage = Stage(at, zoom=zoom, yaw=yaw, pitch=pitch, presence=0.)
        self.steps = {}
        self.labels = [''] * 6
        self.note = None
        self.overlays = []
        self.caption = None
        self.drift = .025

    def texts(self, labels, note=None):
        self.labels = labels
        if note:
            self.note = txt(note, 30, cfg.MUTED).move_to(UP*3.65)
            fit_width(self.note, 12.8)
        return self

    def action(self, index, function):
        self.steps[index] = function

    def add(self, *bodies):
        self.stage.add_body(*bodies)
        return bodies[0]

    def reveal(self, *things, value=1.):
        self.scene.play(*[self.stage.fade(t, value) for t in things], run_time=.8)

    def play(self, key, started):
        show(self.scene, self.stage, .9)
        if self.note:
            self.scene.play(FadeIn(self.note), run_time=.6)
        for i, label in enumerate(self.labels):
            if i:
                beat(self.scene, started, i)
            if label:
                current = caption(label, cfg.WHITE, 38, y=-3.45)
                fit_width(current, 12.6)
                current.set_z_index(30)
                swap(self.scene, self.caption, current, run_time=.6)
                self.caption = current
                self.scene._public_caption = current
            motions = self.steps[i]() if i in self.steps else []
            motions = list(motions or [])
            left = time_left(self.scene, started, i+1) - .08
            if left > .2:
                motions += self.stage.turn(yaw=self.stage.yaw+self.drift)
                self.scene.play(*motions, run_time=left, rate_func=smooth)
        finish(self.scene, started)


def earth(shot, radius=1.6, pos=ORIGIN):
    body = TexturedGlobe(pos, radius, spin=lambda: .012*shot.stage.clock)
    shot.add(Halo(body, cfg.BLUE, reach=1.2, peak=.05), body)
    return body


def star(shot, radius=.7, pos=ORIGIN):
    body = TexturedGlobe(pos, radius, sun=True)
    shot.add(Halo(body, cfg.GOLD, reach=1.3, peak=.07), body)
    return body


def line3(shot, points, color=cfg.CYAN, width=3., opacity=.7):
    return split_trail(shot.stage, points, color, width=width, opacity=opacity, chunks=28)


def ring(shot, radius, color=cfg.CYAN, centre=ORIGIN, opacity=.55):
    return orbit_ring(shot.stage, radius, color, centre=centre, opacity=opacity, width=2.4)


def clock_pair(shot, *, centres=((-4.,.6,0),(4.,.6,0)), radius=1.0, rates=(.72,1.)):
    time = lambda: shot.stage.clock*.65
    near = clock_face(centres[0], radius, cfg.PURPLE, lambda: time()*rates[0], label='lower')
    far = clock_face(centres[1], radius, cfg.CYAN, lambda: time()*rates[1], label='higher')
    shot.scene.play(FadeIn(near), FadeIn(far), run_time=.8)
    shot.overlays.extend([near, far])
    return near, far


def lattice(shot, *, mass=1., counts=(5,3,5), spacing=1.0, body=None):
    grid = ClockLattice(counts=counts, spacing=spacing, mass=mass, opacity=.32, width=1.35,
                        node_radius=.04, pull=.22, rs=.45)
    grid.phase[:] = 0.
    grid.keep_in_frame = True
    shot.add(grid)
    if body is not None:
        shot.add(SphereFrontLayer(grid, [body]))
    return grid


def mannequin(shot, centre, scale=1.):
    """Small lit 3D laboratory figure: no flat cartoon face or globe artwork."""
    p = lambda v: np.asarray(centre())+scale*np.asarray(v)
    parts = [Ball(lambda:p((0,.63,0)), .19*scale, cfg.WHITE),
             Ball(lambda:p((0,.65,.14)), .13*scale, '#577D91'),
             Block(lambda:p((0,.18,0)), (.44*scale,.52*scale,.3*scale), cfg.METAL)]
    for side in (-1,1):
        parts += [Block(lambda side=side:p((side*.15,-.34,0)),(.14*scale,.53*scale,.15*scale),cfg.WHITE),
                  Block(lambda side=side:p((side*.34,.13,0)),(.13*scale,.5*scale,.14*scale),cfg.STEEL)]
    shot.add(*parts)
    return parts


def lab(shot, x=0., floor_height=lambda: -1.4, width=3.):
    # Open front and roof, with individually lit walls. A labelled cutaway.
    parts = [Block(lambda:(x,floor_height(),0),(width,.15,2.),cfg.STEEL),
             Block(lambda:(x,floor_height()+1.5,-1.),(width,3.,.1),'#274764'),
             Block(lambda:(x-width/2,floor_height()+1.5,0),(.1,3.,2.),'#486A82')]
    shot.add(*parts)
    return parts


@sequence('01','A texture-lit Earth and moving Moon reveal the opening falling object; a sparse three-dimensional clock network appears only after the question is introduced.')
def opening(scene):
    s=Shot(scene,zoom=1.28,yaw=.2,pitch=.38)
    globe=earth(s,1.65)
    ring(s,3.15)
    moon=TexturedGlobe(lambda:(3.15*np.cos(s.stage.clock*.13),0,3.15*np.sin(s.stage.clock*.13)),.22,moon=True)
    s.add(moon)
    drop=Knob(2.75)
    stone=s.add(Ball(lambda:(0,drop.value,.4),.09,cfg.WHITE))
    grid=lattice(s,mass=0.,body=globe);grid.presence=0.
    s.action(0,lambda:[drop.to(s.stage,1.75)])
    def introduce():
        s.reveal(grid,value=.6)
        return [set_attr(s.stage,grid,'mass',1.)]
    s.action(3,introduce)
    return s.texts(['A familiar fall','The Moon falls too','Gravity connects them','Space · time · motion','Measure the invisible','How does matter curve spacetime?'])


@sequence('02','A NASA-textured Earth, raised mountain and lit launcher support integrated cannon paths. Each projectile reveals its own short, depth-sorted trail. The circular launch continues in orbit; Moon and spacecraft replace the experiment.')
def cannon(scene):
    s=Shot(scene,at=UP*.2,zoom=1.16,yaw=.24,pitch=.12)
    unit,r0=1.65,1.48
    earth(s,unit)
    a=np.linspace(0,TAU,9)[:-1]
    vertices=np.vstack([np.column_stack([.29*np.cos(a),np.full(8,unit*.985),.25*np.sin(a)]),
                        np.column_stack([.045*np.cos(a),np.full(8,unit*r0-.04),.045*np.sin(a)])])
    faces=[list(range(8)),list(range(8,16))]+[[k,(k+1)%8,(k+1)%8+8,k+8] for k in range(8)]
    mountain=s.add(Solid(vertices,faces,'#8B949B'))
    barrel=s.add(Drum((-.09,unit*r0,0),.06,.1,cfg.METAL,axis=(1,0,0),sectors=2))
    projectiles=[]
    for index,speed in enumerate((0.,.79,1.)):
        pts=pm.cannon_path(speed,r0=r0)
        world=unit*np.column_stack([pts,np.zeros(len(pts))])
        progress=Knob(0.)
        trail=split_trail(s.stage,world,cfg.GREEN if index==2 else cfg.CYAN,width=3.,progress=progress,chunks=48)
        ball=s.add(Ball(lambda p=world,k=progress:sample_path(p,k.value),.07,cfg.WHITE))
        ball.presence=0.
        for part in trail:part.presence=0.
        def launch(ball=ball,trail=trail,k=progress):
            for previous in projectiles[:projectiles.index(ball)]: previous.presence=0.
            s.reveal(ball,*trail)
            return [k.to(s.stage,1.,rate_func=linear)]
        s.action(index,launch);projectiles.append(ball)
    orbit=s.add(TexturedGlobe(lambda:(2.65*np.cos(s.stage.clock*.17),0,2.65*np.sin(s.stage.clock*.17)),.23,moon=True))
    orbit.presence=0.
    def moonshot():
        for body in [mountain,barrel,*projectiles]:body.presence=0.
        s.reveal(orbit)
        return []
    s.action(3,moonshot)
    return s.texts(['Release','Add sideways speed','Keep missing the ground','The falling Moon','Falling together','An orbit is continuous free fall'],'Idealized launch · air resistance omitted')


@sequence('03','Two shaded masses separate in three dimensions. A clean amber attraction arrow becomes shorter as separation grows; the screen carries only the inverse-square result in words.')
def newton(scene):
    s=Shot(scene,pitch=.3,zoom=1.1)
    distance=Knob(2.2)
    star(s,1.05,lambda:(-distance.value,0,0))
    earth(s,.62,lambda:(distance.value,0,0))
    vector=Vector(lambda:(distance.value-.72,0,0),lambda:(distance.value-.72-2.2*(2.2/distance.value)**2,0,0),cfg.AMBER,width=.07)
    s.stage.add_overlay(vector)
    s.action(1,lambda:[distance.to(s.stage,4.4)])
    s.action(4,lambda:[s.stage.fade(vector,0.)])
    return s.texts(['One law for Earth and sky','Twice as far · one quarter the pull','A shared rule','Newton still works','What crosses empty space?','Does the stage take part?'])


@sequence('04','Sun and Mercury occupy a wide, quiet three-dimensional composition. A faint geometric scaffold appears around them and two clocks introduce the idea that the stage itself participates.')
def einstein(scene):
    s=Shot(scene,zoom=1.3,pitch=.35)
    star(s,.85)
    ring(s,2.6)
    s.add(Ball(lambda:(2.6*np.cos(.2*s.stage.clock),0,1.7*np.sin(.2*s.stage.clock)),.16,cfg.METAL))
    grid=lattice(s,mass=0.);grid.presence=0.
    s.action(1,lambda:(s.reveal(grid,value=.4) or []))
    s.action(4,lambda:[set_attr(s.stage,grid,'mass',.7)])
    return s.texts(['A fixed stage?','Time can differ','Changes take time','A tiny puzzle in Mercury','Einstein follows a clue','Imagine falling freely'])


@sequence('05','An open, lit three-dimensional laboratory holds a neutral suited figure and a released ball. Support disappears in free fall; a second laboratory and a rising floor make the local acceleration comparison visible.')
def elevator(scene):
    s=Shot(scene,yaw=.28,pitch=.18,zoom=1.22)
    floor_y=Knob(-1.5); ball_y=Knob(.85)
    room=lab(s,-2.4,lambda:floor_y.value)
    figure_height=Knob(-.88)
    figure=mannequin(s,lambda:(-2.8,figure_height.value,0),.9)
    ball=s.add(Ball(lambda:(-1.6,ball_y.value,.25),.11,cfg.GOLD))
    remote_floor=Knob(-1.5)
    room2=lab(s,2.4,lambda:remote_floor.value); second=mannequin(s,lambda:(2.15,max(-.6,remote_floor.value+.6195),0),.9)
    for body in [*room2,*second]:body.presence=0.
    s.action(0,lambda:[ball_y.to(s.stage,-1.28)])
    def release():
        s.reveal(ball,value=0.)
        ball_y.value=.55
        s.reveal(ball)
        return [figure_height.to(s.stage,-.62)]
    s.action(1,release)
    s.action(3,lambda:(s.reveal(*room2,*second) or []))
    s.action(4,lambda:[remote_floor.to(s.stage,-1.05)])
    return s.texts(['Supported on Earth','The whole room falls','No supporting push','Compare a drifting laboratory','An accelerating floor','The equivalence principle'],'Laboratory cutaway · local comparison')


@sequence('06','A shaded 3D laboratory figure stands on a sprung platform. The support arrow disappears during free fall, then the scene opens onto a realistic Earth and a moving spacecraft sharing a tool\'s orbit.')
def weight(scene):
    s=Shot(scene,pitch=.15,yaw=.3,zoom=1.17)
    y=Knob(-1.35)
    room=lab(s,-2.3,lambda:y.value)
    figure_y=Knob(-.67)
    figure=mannequin(s,lambda:(-2.3,figure_y.value,0),1.)
    support=Vector((-3.15,-1.1,.5),(-3.15,-.3,.5),cfg.TEAL,width=.075)
    s.stage.add_overlay(support)
    globe=earth(s,1.15,(2.25,0,0))
    ring(s,1.95,centre=(2.25,0,0))
    p=lambda:np.array([2.25+1.95*np.cos(.18*s.stage.clock),0,1.95*np.sin(.18*s.stage.clock)])
    s.add(Block(p,(.32,.2,.2),cfg.METAL),Ball(lambda:p()+np.array([0,.27,0]),.055,cfg.GOLD))
    s.action(1,lambda:[s.stage.fade(support,0.),y.to(s.stage,-1.7),figure_y.to(s.stage,-.42)])
    s.action(4,lambda:[s.stage.fade(support,1.),y.to(s.stage,-1.35),figure_y.to(s.stage,-.67)])
    return s.texts(['The floor pushes upward','Free fall removes support','An astronaut shares the fall','Gravity is still present','Standing interrupts free fall','What makes a path natural?'])


@sequence('07','Two three-dimensional mirror clocks exchange light between their ends. Their displayed tick rates differ, with the moving clock\'s longer diagonal track shown beside it; the effect is qualitative and labelled.')
def lightclocks(scene):
    s=Shot(scene,pitch=.12,yaw=.1,zoom=1.2)
    progress=Knob(0.)
    # The moving mirror pair translates while its photon follows a diagonal.
    # Both photons have equal lab-frame speed: one leg is 2.6 vertically for
    # the fixed clock, sqrt(2.6**2+1.5**2) for the passing clock.
    travel=2*np.hypot(2.6,1.5)
    x=lambda:1.5+3.*progress.value
    for y in (-1.35,1.35):
        s.add(Block((-3.,y,0),(1.6,.12,.8),cfg.METAL),
              Block(lambda y=y:(x(),y,0),(1.6,.12,.8),cfg.METAL))
    fixed_y=lambda:-1.3+2.6*(1-abs(2*((progress.value*travel/5.2)%1)-1))
    moving_y=lambda:-1.3+2.6*(1-abs(2*progress.value-1))
    s.add(Ball(lambda:(-3.,fixed_y(),0),.09,cfg.GOLD),
          Ball(lambda:(x(),moving_y(),0),.09,cfg.GOLD))
    u=np.linspace(0,1,151)
    pts=np.column_stack([1.5+3*u,-1.3+2.6*(1-np.abs(2*u-1)),np.zeros(len(u))])
    split_trail(s.stage,pts,cfg.GOLD,width=2.,progress=progress,chunks=40)
    labels=VGroup(txt('stationary',32,cfg.CYAN).move_to([-3.6,-2.,0]),
                  txt('passing',32,cfg.CYAN).move_to([3.6,-2.,0]))
    scene.add(labels)
    s.action(0,lambda:[progress.to(s.stage,.12,rate_func=linear)])
    s.action(1,lambda:[progress.to(s.stage,.5,rate_func=linear)])
    s.action(2,lambda:[progress.to(s.stage,1.,rate_func=linear)])
    s.action(3,lambda:[s.stage.zoom_to(1.05)])
    return s.texts(['A clock made with light','A longer path between ticks','A slower measured clock','Effect enlarged','Elapsed time is physical','Can height change time too?'],'Light-clock comparison · effect exaggerated')


@sequence('08','A texture-lit Earth and raised measuring mast establish height. Large, separated clock faces remain readable on either side while individual gold signals travel between the stations.')
def mountainclocks(scene):
    s=Shot(scene,pitch=.12,yaw=.08)
    earth(s,1.25)
    s.add(Segment((0,1.3,0),(0,2.65,0),cfg.STEEL,width=5),Ball((0,2.65,0),.075,cfg.CYAN))
    near,far=clock_pair(s,centres=((-4.,.7,0),(4.,.7,0)))
    phase=Knob(0.)
    for k in range(3):
        s.add(Ball(lambda k=k:(-3.+6*((s.stage.clock*.12+k/3)%1),2.65,0),.045,cfg.GOLD))
    return s.texts(['Compare identical clocks','Higher ticks faster','A tiny real difference','Compare their signals','Each local clock feels normal','A pattern around matter'],'Clock-rate difference exaggerated')


@sequence('09','Clock signals climb a clear diagonal route above a lit Earth. Pulses are evenly emitted in lower-clock time; a spatial wavelength motif widens toward the higher observer. Two fixed clocks carry the explanation.')
def redshift(scene):
    s=Shot(scene,pitch=.12,yaw=.12)
    earth(s,1.3,(0,-.55,0))
    clock_pair(s,centres=((-4.,.4,0),(4.,.4,0)),radius=.86)
    for k in range(5):
        s.add(Ball(lambda k=k:(-2.8+5.6*((.11*s.stage.clock+k/5)%1),2.2,0),.045,cfg.GOLD))
    x=np.linspace(-2.8,2.8,140)
    line3(s,np.column_stack([x,2.55+.16*np.sin(10*np.log(x+4)),np.zeros_like(x)]),cfg.GOLD,width=2.)
    return s.texts(['Send a flash on each tick','Gravitational redshift','Reverse the comparison','Local light speed stays the same','Source · observer · geometry','Time belongs in gravity'],'Pulse spacing and frequency shift exaggerated')


@sequence('10','A sparse 3D clock network fades up around a realistic globe. Near clocks change colour and rate gradually, with precisely clipped foreground lines so the Earth sits inside the diagram rather than in front of it.')
def measuring(scene):
    s=Shot(scene,zoom=1.3,yaw=.45,pitch=.32)
    globe=earth(s,.7)
    grid=lattice(s,mass=0.,body=globe)
    s.action(2,lambda:[set_attr(s.stage,grid,'mass',1.)])
    return s.texts(['Stations compare measurements','A diagram, not physical rods','Compare near and far clocks','Spatial drawing is schematic','Geometry means measuring rules','What does curvature mean?'],'Clock rates exaggerated · grid displacement schematic')


@sequence('11','A softly lit globe slowly turns beneath a triangle of great-circle routes, revealed one side at a time. The entire triangle remains on the visible hemisphere; an inset flat triangle provides a sparse comparison.')
def triangles(scene):
    s=Shot(scene,zoom=1.32,yaw=.05,pitch=.05)
    globe=earth(s,2.05)
    points=[np.array([0,2.05,0]),np.array([0,0,2.05]),np.array([2.05,0,0])]
    # Shift all vertices toward the visible hemisphere, preserving large arcs.
    points=[2.05*p/np.linalg.norm(p) for p in (np.array([-.65,.65,.7]),np.array([.7,.35,.7]),np.array([-.15,-.7,.85]))]
    sides=[sphere_arc(s.stage,a,b,cfg.GOLD,width=4.) for a,b in zip(points,points[1:]+points[:1])]
    for b in sides:b.presence=0.
    for i,b in enumerate(sides):s.action(i,lambda b=b:(s.reveal(b) or []))
    s.drift=.01
    return s.texts(['Draw a large triangle','Measure its angles','Curvature from within','A limited surface analogy','No outside viewpoint required','Let falling objects measure it'])


@sequence('12','A wireframe well forms gradually. Its central sphere follows the supported bottom of the deforming sheet and a smaller ball follows the sheet normal; segmented trails and foreground clipping preserve depth. The entire analogy fades before the next scene.')
def sheet(scene):
    s=Shot(scene,at=UP*.8,zoom=.9,yaw=.35,pitch=.45)
    depth=Knob(.15)
    profile=lambda r:-depth.value*np.exp(-np.asarray(r)**2/1.6)
    coords=np.linspace(-4.3,4.3,25);X,Z=np.meshgrid(coords,coords,indexing='ij')
    grid=Mesh(lambda:np.stack([X,profile(np.sqrt(X*X+Z*Z)),Z],axis=-1),cfg.CYAN,width=1.5,opacity=.48)
    s.add(grid)
    centre=lambda:np.array([0,supported_height(profile,.48),0])
    ball=s.add(Ball(centre,.48,cfg.GOLD))
    s.add(SphereFrontLayer(grid,[ball]))
    angle=Knob(.5)
    def orbiter():
        a=angle.value;r=2.3
        slope=profile(r)*(-2*r/1.6)
        normal=np.array([-slope*np.cos(a),1.,-slope*np.sin(a)]);normal/=np.linalg.norm(normal)
        return np.array([r*np.cos(a),profile(r),r*np.sin(a)])+.13*normal
    small=s.add(Ball(orbiter,.13,cfg.ROSE))
    s.action(0,lambda:[depth.to(s.stage,1.75),angle.to(s.stage,4.)])
    s.action(1,lambda:[angle.to(s.stage,8.)])
    s.action(4,lambda:[s.stage.fade(grid,.18),s.stage.fade(ball,.18),s.stage.fade(small,.18)])
    return s.texts(['Geometry can guide a path','The sheet already uses gravity','An analogy, not a literal hole','Where is time?','Keep the idea · release the sheet','Measure nearby free falls'],'Rubber-sheet analogy · not a physical model of spacetime')


@sequence('13','A lit Earth sits beneath four freely falling probes. Two horizontal probes converge toward its centre; a vertical pair develops a changing separation. Faint trails replace formulas, and all probes stay above the surface.')
def tides(scene):
    s=Shot(scene,at=UP*.2,yaw=.08,pitch=.12,zoom=1.08)
    earth(s,1.65,(0,-1.,0))
    progress=Knob(0.)
    for side in (-1,1):
        s.add(Ball(lambda side=side:(side*(.78-.3*progress.value),2.4-1.25*progress.value,.25),.09,cfg.CYAN))
    for y in (1.55,2.45):
        s.add(Ball(lambda y=y:(2.8,y-progress.value*(1.15 if y<2 else .75),0),.085,cfg.GOLD))
    s.action(0,lambda:[progress.to(s.stage,.55)])
    s.action(1,lambda:[progress.to(s.stage,1.)])
    return s.texts(['Nearby paths converge','Different heights · different falls','A larger laboratory finds tides','Separation change enlarged','Curvature leaves a measurable pattern','Free fall and curvature coexist'],'Tidal motion exaggerated')


@sequence('14','A texture-lit Earth and a spacecraft follow depth-sorted orbits. A straight tangent briefly supplies a local comparison, then a sparse clock grid connects the free path with measurements of time without deriving an equation.')
def paths(scene):
    s=Shot(scene,zoom=1.18,yaw=.2,pitch=.45)
    globe=earth(s,1.6)
    ring(s,2.9)
    theta=lambda:.14*s.stage.clock+.7
    p=lambda:np.array([2.9*np.cos(theta()),0,2.9*np.sin(theta())])
    s.add(Block(p,(.32,.18,.2),cfg.METAL),Ball(lambda:p()+np.array([0,.28,0]),.065,cfg.GOLD))
    tangent=s.add(Curve(np.array([[2.9,0,-1.1],[2.9,0,1.1]]),cfg.WHITE,width=2.,dashed=True,opacity=.6));tangent.presence=0.
    grid=lattice(s,mass=.8,body=globe);grid.presence=0.
    s.action(1,lambda:(s.reveal(tangent) or []))
    def clocks():
        s.reveal(grid,value=.4)
        return [s.stage.fade(tangent,0.)]
    s.action(3,clocks)
    return s.texts(['A shared free path','Locally straight','A map can look curved','Time and position belong together','Clocks do not pull objects','What shapes the geometry?'],'Clock network schematic · effect enlarged')


@sequence('15','Two separate lit 3D closed boxes make the heat/light thought experiments concrete. Small energy beads remain inside the walls, with heating represented by faster motion. A restrained comparison avoids pretending the mass change is visible at real scale.')
def energy(scene):
    s=Shot(scene,yaw=.3,pitch=.3)
    speed=Knob(.5)
    for x in (-2.4,2.4):
        # Open-front schematic of closed systems; front containment is a faint face.
        for y in (-1.1,1.1):s.add(Block((x,y,0),(2.6,.1,1.8),cfg.STEEL))
        for xx in (x-1.3,x+1.3):s.add(Block((xx,0,0),(.1,2.2,1.8),cfg.STEEL))
        s.add(Face([(x-1.3,-1.1,-.9),(x+1.3,-1.1,-.9),(x+1.3,1.1,-.9),(x-1.3,1.1,-.9)],cfg.PANEL_2,.8))
    rng=np.random.default_rng(cfg.SEED)
    phases=rng.uniform(0,TAU,(12,3))
    for i,phase in enumerate(phases):
        x=-2.4 if i<6 else 2.4
        s.add(Ball(lambda x=x,p=phase:(x+.95*np.sin(speed.value*s.stage.clock+p[0]),.8*np.sin(speed.value*s.stage.clock*1.3+p[1]),.5*np.sin(speed.value*s.stage.clock*.8+p[2])),.07,cfg.CORAL if i<6 else cfg.GOLD))
    s.action(1,lambda:[speed.to(s.stage,1.25)])
    return s.texts(['Gravity notices energy','Add heat','Confine light','Count the complete system','The real mass change is tiny','More than counting particles'],'Closed-system thought experiments · cutaway view')


@sequence('16','A luminous compact star shows a spherical, slowly pulsing cutaway. Short radial arrows explain pressure and inward attraction, revealed in separate beats to avoid clutter.')
def pressure(scene):
    s=Shot(scene,pitch=.3,yaw=.25,zoom=1.3)
    star(s,1.55)
    arrows=[]
    for angle in np.linspace(0,TAU,6,endpoint=False):
        direction=np.array([np.cos(angle),np.sin(angle),0])
        arrow=Vector(1.7*direction,2.35*direction,cfg.CORAL,width=.055,tip=.2)
        arrow.presence=0.;s.stage.add_overlay(arrow);arrows.append(arrow)
    s.action(0,lambda:(s.reveal(*arrows) or []))
    s.action(4,lambda:[s.stage.fade(a,.35) for a in arrows])
    return s.texts(['Pressure helps support a star','Pressure also contributes to gravity','Important in compact stars','A schematic view','Energy · momentum · pressure · stress','Matter has an internal life'],'Compact-star schematic · not to scale')


@sequence('17','A sparse clock lattice surrounds a growing shaded source. A single propagating signal ring represents finite communication delay, explicitly separated from a gravitational-wave simulation.')
def feedback(scene):
    s=Shot(scene,zoom=1.3,yaw=.45,pitch=.32)
    mass=s.add(Ball(ORIGIN,.52,cfg.CORAL));grid=lattice(s,mass=.1,body=mass)
    pulse=Knob(.75)
    wave=Curve(lambda:np.column_stack([pulse.value*np.cos(np.linspace(0,TAU,90)),np.zeros(90),pulse.value*np.sin(np.linspace(0,TAU,90))]),cfg.GOLD,width=3.,opacity=.65)
    wave.presence=0.;s.add(wave)
    s.action(0,lambda:[set_attr(s.stage,grid,'mass',.7)])
    s.action(1,lambda:[set_attr(s.stage,grid,'mass',1.)])
    def propagate():
        s.reveal(wave)
        return [pulse.to(s.stage,3.6),s.stage.fade(wave,.1)]
    s.action(4,propagate)
    return s.texts(['Change the contents','Geometry and motion evolve','The framework is a diagram','No instant update','A change takes time to arrive','One evolving physical system'],'Propagation diagram · not a gravitational-wave simulation')


@sequence('18','A single field equation fades in briefly between two plain-language labels, then yields to a mass, clocks and a free orbit. No tensor components, derivation, or coupling constants appear.')
def equation(scene):
    s=Shot(scene,at=DOWN*.1,zoom=1.06,yaw=.35,pitch=.4)
    mass=s.add(Ball(ORIGIN,.55,cfg.CORAL));grid=lattice(s,mass=.8,body=mass)
    formula=eq(r'G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}',48).move_to(UP*2.7)
    fit_width(formula,10.)
    words=VGroup(txt('geometry',34,cfg.CYAN).move_to([-4.4,1.5,0]),txt('contents',34,cfg.CORAL).move_to([4.4,1.5,0]))
    def first():
        scene.play(FadeIn(formula),FadeIn(words),run_time=1.2)
        return []
    s.action(0,first)
    s.action(2,lambda:(scene.play(FadeOut(formula),FadeOut(words),run_time=.8) or []))
    return s.texts(['One relationship','Geometry ↔ contents','Predict what instruments measure','A tested physical law','The deeper mechanism remains open','Test the predictions'])


@sequence('19','A shaded Sun anchors a precessing elliptical orbit. Depth-sorted short arcs reveal successive passes smoothly; a gold marker follows the turning closest point. The precession is deliberately magnified.')
def mercury(scene):
    s=Shot(scene,zoom=1.1,pitch=.65,yaw=.1)
    star(s,.5)
    progress=Knob(0.)
    pts=pm.precessing_orbit(3.,e=.4,shift_per_orbit=.4,samples=900)*2.1
    # Model utility returns x,y planar points.
    if pts.shape[1]==2:pts=np.column_stack([pts[:,0],np.zeros(len(pts)),pts[:,1]])
    trail=split_trail(s.stage,pts,cfg.CYAN,width=2.6,progress=progress,chunks=70)
    s.add(Ball(lambda:sample_path(pts,progress.value),.1,cfg.METAL))
    for i in range(6):s.action(i,lambda i=i:[progress.to(s.stage,(i+1)/6,rate_func=linear)])
    return s.texts(['Mercury leaves a remainder','Einstein supplies the missing turn','Track the closest approach','A prediction that worked','Newton remains an excellent approximation','Now test a beam of light'],'Orbital precession exaggerated')


@sequence('20','A wide three-dimensional optical bench separates background source, lens and observer. Two subdivided curved ray bundles reveal progressively, then a right-hand image plane produces two images and an Einstein ring as alignment improves.')
def lensing(scene):
    s=Shot(scene,yaw=.08,pitch=.25,zoom=.92)
    source=Ball((-5.1,0,0),.17,cfg.GOLD);lens=Ball((0,0,0),.7,cfg.CYAN)
    s.add(Halo(source,cfg.GOLD,peak=.1),source,Halo(lens,cfg.BLUE,peak=.08),lens)
    observer=s.add(Block((5.15,0,0),(.18,.32,.32),cfg.METAL))
    progress=Knob(0.)
    rays=[]
    for sign in (-1,1):
        x=np.linspace(-5.,5.,180)
        # Smooth schematic ray bundle; not a numerical lens reconstruction.
        z=sign*1.1*np.sin(np.pi*(x+5)/10)
        pts=np.column_stack([x,z,np.zeros(len(x))])
        rays+=split_trail(s.stage,pts,cfg.GOLD,width=2.5,progress=progress,chunks=36)
    s.action(0,lambda:[progress.to(s.stage,.5)])
    s.action(2,lambda:[progress.to(s.stage,1.)])
    screen=Stage([4.6,.3,0],zoom=1.15,presence=0.)
    image_panel=panel(3.55,3.8,opacity=.95).move_to([4.6,.55,0])
    image_label=txt('observed image',32,cfg.GOLD).move_to([4.6,2.,0])
    image1=Ball((0,.7,0),.13,cfg.GOLD);image2=Ball((0,-.7,0),.13,cfg.GOLD)
    screen.add_body(image1,image2)
    theta=np.linspace(0,TAU,120)
    hoop=Curve(np.column_stack([.9*np.cos(theta),.9*np.sin(theta),np.zeros(len(theta))]),cfg.GOLD,width=4.)
    hoop.presence=0.;screen.add_body(hoop)
    def images():
        scene.play(s.stage.glide([-2.,.5,0]),s.stage.zoom_to(.65),FadeIn(image_panel),FadeIn(image_label),run_time=1.2)
        scene.add(screen);scene.play(screen.fade(screen,1.),run_time=.8)
        return []
    s.action(3,images)
    s.action(4,lambda:[screen.fade(image1,0.),screen.fade(image2,0.),screen.fade(hoop,1.)])
    s.action(5,lambda:[s.stage.fade(r,.15) for r in rays])
    s.overlays.append(screen)
    return s.texts(['Light follows geometry','The eclipse test · 1919','Trace the apparent direction','One source · multiple images','An image can become a ring','Gravity becomes a telescope'],'Source → lens → observer · schematic, not to scale')


@sequence('21','A realistic Earth rotates inside independent orbit arcs. A lit satellite sends individual gold signals toward a surface receiver. Large clock faces are separated from the globe, and a single net daily offset appears without a calculation table.')
def gps(scene):
    s=Shot(scene,zoom=1.08,yaw=.35,pitch=.52)
    earth(s,1.65)
    ring(s,3.1)
    p=lambda:np.array([3.1*np.cos(.12*s.stage.clock),0,3.1*np.sin(.12*s.stage.clock)])
    s.add(Block(p,(.22,.23,.22),cfg.METAL))
    for sign in (-1,1):s.add(Block(lambda sign=sign:p()+np.array([sign*.38,0,0]),(.5,.06,.36),'#2F5D99'))
    receiver=np.array([0,1.7,0]);s.add(Ball(receiver,.075,cfg.TEAL))
    signals=[]
    for k in range(3):
        b=s.add(Ball(lambda k=k:p()*(1-((.12*s.stage.clock+k/3)%1))+receiver*((.12*s.stage.clock+k/3)%1),.04,cfg.GOLD));signals.append(b)
    def clocks():
        lower,higher=clock_pair(s,centres=((-5.6,.5,0),(5.6,.5,0)),radius=.68,rates=(1.,1.1))
        for face,name in ((lower,'Earth'),(higher,'satellite')):
            replacement=txt(name,32,face.tag.get_color()).move_to(face.tag)
            face.remove(face.tag);face.add(replacement);face.tag=replacement
        return []
    s.action(2,clocks)
    return s.texts(['Position comes from timing','Tiny timing errors matter','Motion and height both count','Millionths of a second matter','The system corrects for relativity','Geometry helps you find your way'],'Clock rates exaggerated · Earth and orbit not to scale')


@sequence('22','A slowly inspiralling black-hole pair emits a smooth evolving wavefront diagram. In the next beat, a separated ring of test masses and perpendicular detector arms show stretching and squeezing; all distortions are labelled as exaggerated.')
def waves(scene):
    s=Shot(scene,at=LEFT*2.7+UP*.5,zoom=.85,yaw=.2,pitch=.55)
    model=Inspiral(merge_at=120.,a0=1.45,omega0=.5)
    for sign in (-1,1):
        pos=lambda sign=sign:np.array([sign*model.separation(s.stage.clock)*np.cos(model.phase(s.stage.clock)),0,sign*model.separation(s.stage.clock)*np.sin(model.phase(s.stage.clock))])
        hole=Ball(pos,.3,cfg.VOID);s.add(Halo(hole,cfg.PURPLE,reach=1.4,peak=.08),hole)
        ringbody=Curve(lambda pos=pos:pos()+np.column_stack([.32*np.cos(np.linspace(0,TAU,60)),np.zeros(60),.32*np.sin(np.linspace(0,TAU,60))]),cfg.GOLD,width=2.)
        s.add(ringbody)
    coords=np.linspace(-3.2,3.2,21);X,Z=np.meshgrid(coords,coords,indexing='ij')
    radius=np.sqrt(X*X+Z*Z)
    wave=Mesh(lambda:np.stack([X,.10*np.sin(2.2*radius-model.phase(s.stage.clock))*np.exp(-.12*radius),Z],axis=-1),cfg.CYAN,width=1.25,opacity=.28)
    wave.bias=-20.;s.add(wave)
    detector=Stage(RIGHT*3.8+UP*.5,zoom=1.05,pitch=.1,presence=0.)
    amplitude=Knob(0.)
    for a in np.linspace(0,TAU,16,endpoint=False):
        detector.add_body(Ball(lambda a=a:(1.65*(1+amplitude.value*np.sin(detector.clock*.9))*np.cos(a),1.65*(1-amplitude.value*np.sin(detector.clock*.9))*np.sin(a),0),.065,cfg.CYAN))
    for a,b in [((-1.4,-1.4,0),(1.4,-1.4,0)),((-1.4,-1.4,0),(-1.4,1.4,0))]:detector.add_body(Segment(a,b,cfg.TEAL,width=5))
    def reveal_detector():
        scene.add(detector);scene.play(detector.fade(detector,1.),run_time=.8)
        return [amplitude.to(detector,.16)]
    s.action(2,reveal_detector)
    return s.texts(['A changing source','Energy leaves the binary','Stretch · squeeze · reverse','Compare perpendicular arms','LIGO detects the signal · 2015','A rising frequency becomes a chirp'],'Detector distortion vastly exaggerated · diagram, not merger simulation')


@sequence('23','A sparse lattice contains one source that separates into two translucent alternatives. No speculative microscopic texture is depicted as measured reality. The alternatives reunite before the final synthesis.')
def frontier(scene):
    s=Shot(scene,zoom=1.35,yaw=.45,pitch=.4)
    grid=lattice(s,mass=.45)
    separation=Knob(0.)
    bodies=[]
    for sign in (-1,1):
        body=Ball(lambda sign=sign:(sign*separation.value,0,0),.38,cfg.PURPLE);body.presence=.78
        s.add(Halo(body,cfg.PURPLE,reach=1.45,peak=.1),body);bodies.append(body)
    s.action(2,lambda:[separation.to(s.stage,1.2)])
    s.action(5,lambda:[separation.to(s.stage,0.)])
    return s.texts(['A successful theory can be incomplete','The quantum question remains','Which gravitational description?','An illustration of alternatives','Curiosity is not confirmation','What might lie deeper?'],'Quantum thought experiment · no confirmed microscopic picture')


@sequence('24','The film returns to its original realistic Earth, Moon, falling probe and clock network. The grid appears only while the narration explains measurement, then fades completely to leave the globe and light; the title appears once as an end card.')
def closing(scene):
    s=Shot(scene,zoom=1.28,yaw=.2,pitch=.38)
    globe=earth(s,1.65)
    ring(s,3.1)
    s.add(TexturedGlobe(lambda:(3.1*np.cos(s.stage.clock*.12),0,3.1*np.sin(s.stage.clock*.12)),.22,moon=True))
    grid=lattice(s,mass=.9,body=globe);grid.presence=0.
    s.action(1,lambda:(s.reveal(grid,value=.6) or []))
    s.action(5,lambda:[s.stage.fade(grid,0.)])
    return s.texts(['Look at falling again','Clocks · distances · free paths','Matter and geometry evolve together','A measurable relationship','A deeper question remains','Stay curious'])


def play_public(scene, key):
    scene._active_group = key
    scene._group_part = 0
    scene._group_started = float(scene.time)
    try:
        started = start(scene, key)
        # Record the newly exported narration before attaching production audio.
        shot = BUILDERS[key](scene)
        shot.play(key, started)
    finally:
        scene._active_group = None
