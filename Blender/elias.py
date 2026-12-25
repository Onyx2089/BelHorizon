"""Elias Morel : corps, tête, mains et squelette. Il regarde vers -Y ; sa gauche est vers +X. Taille 1,80 m."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outils import *

COTES = (("G", 1), ("D", -1))
EPAULE, LB, LA = Vector((0.176, 0.005, 1.42)), 0.29, 0.255          # bras, avant-bras
SENS = Vector((math.sin(math.radians(40)), 0, -math.cos(math.radians(40))))   # bras écartés au repos
DEHORS = Vector((math.cos(math.radians(40)), 0, math.sin(math.radians(40))))
DEVANT = Vector((0, -1, 0))
HANCHE, GENOU, CHEVILLE = Vector((0.092, 0, 0.92)), Vector((0.098, -0.006, 0.5)), Vector((0.1, 0.012, 0.09))
DOIGTS = [(-0.031, 0.072), (-0.0105, 0.082), (0.0105, 0.077), (0.030, 0.06)]   # place dans la paume, longueur


class Peau:
    """Volumes fermés, chacun attaché aux os par des poids."""
    def __init__(self, nom): self.nom, self.som, self.fac, self.mats, self.poids = nom, [], [], [], []

    def ajoute(self, sommets, faces, mat, poids):
        bm = bmesh.new(); v = [bm.verts.new(s) for s in sommets]
        for f in faces: bm.faces.new([v[i] for i in f])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        d = len(self.som); bm.verts.index_update()
        for x in bm.verts: self.som.append(x.co.copy()); self.poids.append(poids(x.co) if callable(poids) else {poids: 1})
        for f in bm.faces:
            self.fac.append([d + x.index for x in f.verts]); self.mats.append(mat(f.calc_center_median()) if callable(mat) else mat)
        bm.free()

    def anneaux(self, an, mat, poids, bouts=True):
        n = len(an[0]); s = [p for a in an for p in a]
        f = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(an) - 1) for k in range(n)]
        if bouts: f += [tuple(range(n))[::-1], tuple((len(an) - 1) * n + k for k in range(n))]
        self.ajoute(s, f, mat, poids)

    def boite(self, c, t, mat, poids, tourne=None):
        c = Vector(c); s = [Vector((x * t[0] / 2, y * t[1] / 2, z * t[2] / 2)) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
        if tourne: s = [tourne @ p for p in s]
        self.ajoute([c + p for p in s], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat, poids)

    def fini(self, squelette):
        me = bpy.data.meshes.new(self.nom); me.from_pydata([tuple(p) for p in self.som], [], self.fac)
        noms = list(dict.fromkeys(self.mats))
        for m in noms: me.materials.append(matieres[m])
        for f, m in zip(me.polygons, self.mats): f.material_index = noms.index(m); f.use_smooth = False
        o = bpy.data.objects.new(self.nom, me); bpy.context.scene.collection.objects.link(o)
        for i, p in enumerate(self.poids):
            for os_, w in p.items():
                if w > 0.001: (o.vertex_groups.get(os_) or o.vertex_groups.new(name=os_)).add([i], w, "REPLACE")
        o.parent = squelette; o.modifiers.new("Squelette", "ARMATURE").object = squelette
        print("OBJET", self.nom, sum(len(f) - 2 for f in self.fac), "triangles"); return o


def rond(c, u, v, ru, rv, n=8, puissance=1.0, phase=0.5):
    r = []
    for k in range(n):
        a = 2 * math.pi * (k + phase) / n; x, y = math.sin(a), math.cos(a)
        r.append(Vector(c) + u * ru * math.copysign(abs(x) ** puissance, x) + v * rv * math.copysign(abs(y) ** puissance, y))
    return r


def melange(t, etapes, l=0.045):
    """etapes : [(os, fin), …, (os, None)]. Passage doux d'un os au suivant autour de chaque fin."""
    p, reste = {}, 1.0
    for os_, fin in etapes:
        a = 1.0 if fin is None else min(1, max(0, (fin + l - t) / (2 * l)))
        p[os_] = p.get(os_, 0) + reste * a; reste *= 1 - a
    return p


def miroir(p, m): return Vector((p.x * m, p.y, p.z))


# ---------- Squelette ----------
arm = bpy.data.armatures.new("Squelette"); sq = bpy.data.objects.new("Elias", arm)
bpy.context.scene.collection.objects.link(sq); bpy.context.view_layer.objects.active = sq
bpy.ops.object.mode_set(mode="EDIT")
def os_(nom, a, b, parent=None):
    e = arm.edit_bones.new(nom); e.head, e.tail = a, b
    if parent: e.parent = arm.edit_bones[parent]
os_("Bassin", (0, 0, 0.93), (0, 0, 1.05)); os_("Dos", (0, 0, 1.05), (0, 0, 1.25), "Bassin"); os_("Poitrine", (0, 0, 1.25), (0, 0, 1.48), "Dos")
os_("Cou", (0, 0.015, 1.48), (0, 0.005, 1.56), "Poitrine"); os_("Tete", (0, 0.005, 1.56), (0, 0.005, 1.8), "Cou")
COUDE, POIGNET = EPAULE + SENS * LB, EPAULE + SENS * (LB + LA)
def doigt(y, l):
    a = POIGNET + SENS * 0.092 - DEVANT * y; return a, a + SENS * l * 0.52, a + SENS * l
POUCE = [POIGNET + SENS * 0.025 + DEVANT * 0.026 - DEHORS * 0.004]
sp = (SENS * 0.78 + DEVANT * 0.55 - DEHORS * 0.3).normalized(); POUCE += [POUCE[0] + sp * 0.045, POUCE[0] + sp * 0.082]
for c, m in COTES:
    M = lambda p: miroir(p, m)
    os_("Epaule." + c, (0.03 * m, 0, 1.44), M(EPAULE), "Poitrine"); os_("Bras." + c, M(EPAULE), M(COUDE), "Epaule." + c)
    os_("AvantBras." + c, M(COUDE), M(POIGNET), "Bras." + c); os_("Main." + c, M(POIGNET), M(POIGNET + SENS * 0.09), "AvantBras." + c)
    for i, (y, l) in enumerate(DOIGTS):
        a, b, d = doigt(y, l); os_(f"Doigt{i + 1}a.{c}", M(a), M(b), "Main." + c); os_(f"Doigt{i + 1}b.{c}", M(b), M(d), f"Doigt{i + 1}a.{c}")
    os_("Pouce1." + c, M(POUCE[0]), M(POUCE[1]), "Main." + c); os_("Pouce2." + c, M(POUCE[1]), M(POUCE[2]), "Pouce1." + c)
    os_("Cuisse." + c, M(HANCHE), M(GENOU), "Bassin"); os_("Tibia." + c, M(GENOU), M(CHEVILLE), "Cuisse." + c)
    os_("Pied." + c, M(CHEVILLE), (0.1 * m, -0.13, 0.03), "Tibia." + c)
bpy.ops.object.mode_set(mode="OBJECT")

# Grandes facettes, plis en losanges, visage sans bouche : couleurs dans couleurs.txt.
X,Y,Z=Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1)); corps,tete=Peau("EliasCorps"),Peau("EliasTete")
def buste(p): return melange(p.z,[("Bassin",1.02),("Dos",1.24),("Poitrine",None)],.07)

def tissu(o,an,mat,poids,force,ferme=True,bouts=(True,True),graine=1,axe=None,penche=None):
    """Grille d'anneaux : un sommet sur deux ressort, les diagonales suivent les arêtes. force(i,k) : hauteur du pli."""
    h=random.Random(graine); n=len(an[0]); som=[]
    for i,a in enumerate(an):
        c=sum(a,Vector())/n
        for k,p in enumerate(a):
            f=force(i,k); s=1 if (i+k)%2==0 else -1; g=h.uniform(.15,1.45) if penche else 1+s*h.uniform(-.35,.35)
            som.append(p+(p-c).normalized()*f*s*g+((axe or Z)*(f*h.uniform(-.9,.9)+(penche(i)*math.sin(2*math.pi*(k+.5)/n+i*1.1) if penche else 0))))
    fac=[]
    for i in range(len(an)-1):
        for k in range(n if ferme else n-1):
            a,b,c,d=i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k
            fac+=[(a,b,c),(a,c,d)] if (i+k)%2==0 else [(a,b,d),(b,c,d)]
    if bouts[0]: fac.append(tuple(range(n))[::-1])
    if bouts[1]: fac.append(tuple((len(an)-1)*n+k for k in range(n)))
    o.ajoute(som,fac,mat,poids); return som
def solide(o,pts,F,mat,poids): o.ajoute([Vector(p) for p in pts],F,mat,poids)
def prisme(o,contour,vers,mat,poids):
    """Plaque : contour (points), poussée de `vers`."""
    c=[Vector(p) for p in contour]; n=len(c); solide(o,c+[p+Vector(vers) for p in c],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],mat,poids)

# ---------- Veste ouverte ----------
#      z     demi-largeur profondeur  centre  ouverture (demi-largeur devant)
VE=[(.955,.171,.122,.004,.058),(.985,.186,.134,.002,.060),(1.035,.186,.133,.002,.062),(1.10,.183,.130,.004,.064),(1.17,.190,.133,.007,.066),(1.25,.206,.138,.010,.069),(1.33,.219,.139,.014,.073),(1.395,.219,.131,.018,.078),(1.442,.193,.114,.021,.083),(1.474,.138,.096,.022,.086)]
NV=13
def arc(z,a,b,cy,ouv,plus=0,n=NV):
    """Arc autour du torse, ouvert devant, du côté droit (x<0) au côté gauche par le dos."""
    t0=math.asin(min(.95,ouv/(a+plus))); r=[]
    for k in range(n):
        t=t0+(2*math.pi-2*t0)*k/(n-1); s,c=math.sin(t),math.cos(t); r.append(Vector((-math.copysign(abs(s)**.86,s)*(a+plus),cy-math.copysign(abs(c)**.86,c)*(b+plus),z)))
    return r
def fv(i,k):
    b=min(k,NV-1-k); z=VE[i][0]
    if b==0: return .0
    return (.0062 if z<1.06 else .0040 if z<1.2 else .0052)*(.6 if b==1 else 1)
ext=tissu(corps,[arc(*q) for q in VE],"Veste",buste,fv,False,(False,False),4)
ins=[arc(*q,-.013) for q in VE]; N=NV
solide(corps,[p for a in ins for p in a],[(i*N+k,(i+1)*N+k,(i+1)*N+k+1,i*N+k+1) for i in range(len(VE)-1) for k in range(N-1)],"VesteOrange",buste)
for k,m in ((0,-1),(N-1,1)):      # revers orange : une bande épaisse qui borde l'ouverture
    som,F=[],[]
    for i,q in enumerate(VE):
        p=ext[i*N+k]; som+=[p+Vector((m*.003,-.006,0)),p+Vector((-m*.021,-.004,0)),p+Vector((-m*.021,.012,0)),p+Vector((m*.003,.010,0))]
    for i in range(len(VE)-1): F+=[(i*4+a,i*4+(a+1)%4,(i+1)*4+(a+1)%4,(i+1)*4+a) for a in range(4)]
    solide(corps,som,F+[(0,1,2,3),tuple(len(som)-4+a for a in range(4))],"VesteOrange",buste)
# bande du bas, épaisse, ouverte devant
BA=[(.898,.168,.120,.004,.062),(.905,.176,.127,.004,.062),(.955,.180,.130,.004,.062),(.963,.170,.121,.004,.062)]; b_=[arc(*q) for q in BA]; dedans=[arc(*q,-.022) for q in BA]
solide(corps,[p for a in b_ for p in a]+dedans[0]+dedans[3],[(i*N+k,i*N+k+1,(i+1)*N+k+1,(i+1)*N+k) for i in range(3) for k in range(N-1)]+[(4*N+k,4*N+k+1,k+1,k) for k in range(N-1)]+[(3*N+k,3*N+k+1,5*N+k+1,5*N+k) for k in range(N-1)]+[(0,N,2*N,3*N,5*N,4*N),(N-1,2*N-1,3*N-1,4*N-1,6*N-1,5*N-1)],"VesteOmbre",buste)
# Grand col évasé, doublé d'orange
NC=11
def col(z0,z1,a,b,cy,ouv):
    r=[]
    for k in range(NC):
        t=math.radians(ouv)+(2*math.pi-2*math.radians(ouv))*k/(NC-1); u=(1-math.cos(t))/2; r.append(Vector((-math.sin(t)*a,cy-math.cos(t)*b,z0+(z1-z0)*u)))
    return r
CO=[col(1.400,1.462,.128,.122,.016,38),col(1.452,1.508,.150,.136,.022,43),col(1.497,1.566,.153,.136,.026,49),col(1.495,1.565,.133,.117,.024,49),col(1.44,1.475,.086,.078,.02,44)]
coul=lambda c: "Veste"
tissu(corps,CO[:3],"Veste","Poitrine",lambda i,k:.0035 if 0<k<NC-1 else 0,False,(False,False),9)
som=[p for a in CO[2:] for p in a]; solide(corps,som,[(i*NC+k,(i+1)*NC+k,(i+1)*NC+k+1,i*NC+k+1) for i in range(2) for k in range(NC-1)],lambda c:"VesteOrange","Poitrine")
for k in (0,NC-1): solide(corps,[a[k] for a in CO],[(0,1,2,3,4)],"Veste","Poitrine"); 
# Poches de poitrine et du bas
for m in (-1,1):
    f=lambda x,z,e: (m*x,.012-.139*(1-(x/.222)**2.4)**(1/2.4)-e,z)
    prisme(corps,[f(.102,1.285,.012),f(.158,1.292,.012),f(.158,1.268,.012),f(.13,1.255,.013),f(.102,1.262,.012)],(0,.022,0),"VesteOmbre","Poitrine")

# ---------- Maillot, foulard, ceinture ----------
MA=[(.90,.150,.100),(1.0,.155,.108),(1.1,.156,.108),(1.2,.168,.113),(1.3,.180,.118),(1.38,.172,.108),(1.45,.105,.080)]
tissu(corps,[rond((0,.008,z),X,DEVANT,a,b,12,.86) for z,a,b in MA],"Maillot",buste,lambda i,k:.0028,True,(True,True),7)
FO=[(1.318,.012,.012,-.112),(1.372,.052,.034,-.084),(1.422,.088,.074,-.024),(1.466,.090,.082,.002),(1.500,.078,.070,.012),(1.516,.062,.054,.014)]
tissu(corps,[rond((0,cy,z),X,DEVANT,a,b,10,.9,0 if i%2 else .5) for i,(z,a,b,cy) in enumerate(FO)],"Foulard","Poitrine",lambda i,k:.009 if 0<i<5 else 0,True,(True,True),3)
corps.anneaux([rond((0,.004,z),X,DEVANT,a,b,12,.84) for z,a,b in ((.888,.158,.110),(.892,.163,.115),(.927,.163,.115),(.931,.157,.109))],"Cuir","Bassin")
prisme(corps,[(-.030,-.117,.886),(.030,-.117,.886),(.037,-.117,.909),(.030,-.117,.933),(-.030,-.117,.933),(-.037,-.117,.909)],(0,-.014,0),"Boucle","Bassin")
prisme(corps,[(-.012,-.131,.898),(.012,-.131,.898),(.017,-.131,.909),(.012,-.131,.921),(-.012,-.131,.921),(-.017,-.131,.909)],(0,-.005,0),"CuirFonce","Bassin")

# ---------- Manches, mitaines ----------
W=LB+LA
#       le long du bras, largeur, profondeur, pli
MAN=[(-.050,.018,.030,0),(-.028,.040,.054,0),(.012,.060,.073,.002),(.070,.069,.079,.003),(.140,.069,.077,.004),(.205,.063,.070,.007),(.248,.066,.071,.010),(.288,.060,.066,.011),(.330,.067,.072,.010),(.385,.063,.068,.009),(.424,.069,.074,.011),(.458,.063,.068,.010),(.480,.056,.060,.004),(.494,.043,.047,0)]
for c,m in COTES:
    M=lambda p: miroir(p,m); u=M(DEHORS); t_=lambda p:(miroir(p,m)-EPAULE).dot(SENS)
    bras=lambda p: melange(t_(p),[("Bras."+c,LB),("AvantBras."+c,None)],.05)
    A=lambda t,a,b,n=8,ph=.5: rond(M(EPAULE+SENS*t),u,DEVANT,a,b,n,.92,ph)
    tissu(corps,[A(t,a,b) for t,a,b,_ in MAN],"Veste",bras,lambda i,k:MAN[i][3],True,(True,True),13,M(SENS),lambda i:.011 if 4<i<12 else .004 if 2<i<5 else 0)
    corps.anneaux([A(t,a,b) for t,a,b in ((.486,.045,.049),(.492,.052,.056),(.532,.050,.054),(.538,.040,.044))],"VesteOrange","AvantBras."+c)
    corps.anneaux([A(t,a,b) for t,a,b in ((.500,.054,.058),(.504,.0555,.0595),(.514,.0555,.0595),(.518,.054,.058))],"VesteOmbre","AvantBras."+c)
    main=lambda p: melange(t_(p),[("AvantBras."+c,W),("Main."+c,None)],.02)
    H=lambda t,a,b,d=0: [M(EPAULE+SENS*t+DEHORS*(d+x*a)+DEVANT*y*b) for x,y in ((1,-.55),(1,.55),(.45,1),(-.6,1),(-1,.5),(-1,-.5),(-.6,-1),(.45,-1))]
    corps.anneaux([H(W-.03,.022,.030),H(W,.021,.031),H(W+.032,.0205,.043),H(W+.075,.0185,.049),H(W+.099,.0145,.047)],"Cuir",main)
    prisme(corps,[M(EPAULE+SENS*a+DEHORS*.018+DEVANT*b) for a,b in ((W+.022,-.022),(W+.022,.022),(W+.076,.032),(W+.088,0),(W+.076,-.032))],M(DEHORS*.0065),"CuirFonce","Main."+c)
    def bout(pts,r,noms,uu,vv,coupe,mat2="Peau"):
        a,b,d=pts; e=(d-a).normalized(); L=(d-a).length; k=(b-a).length; poi=lambda p: melange((miroir(p,m)-a).dot(e),[(noms[0],k),(noms[1],None)],.008)
        an=lambda l:[rond(M(a+e*t),M(uu),M(vv) if vv is not DEVANT else vv,r*f,r*f*1.08,6,.85) for t,f in l]
        corps.anneaux(an(((-.016,1.0),(coupe-.004,1.14),(coupe,1.1))),"Cuir",poi)
        corps.anneaux(an(((coupe-.004,.96),(max(k,coupe+.003),1.0),(L-.007,.92),(L,.6))),mat2,poi)
    for i,(y,l) in enumerate(DOIGTS): bout(doigt(y,l),.0106 if i<3 else .0094,(f"Doigt{i+1}a.{c}",f"Doigt{i+1}b.{c}"),DEHORS,DEVANT,l*.40)
    uu=sp.orthogonal().normalized(); bout(POUCE,.0132,("Pouce1."+c,"Pouce2."+c),uu,sp.cross(uu),.036)

# ---------- Pantalon et bottes ----------
corps.anneaux([rond((0,.004,z),X,DEVANT,a,b,12,.86) for z,a,b in ((.800,.022,.050),(.835,.090,.092),(.880,.156,.113),(.915,.158,.110))],"Pantalon","Bassin")
JA=[(.915,.076,.052,.094,0),(.862,.088,.088,.114,.002),(.790,.095,.089,.110,.004),(.722,.097,.083,.102,.007),(.672,.098,.081,.098,.004),(.602,.099,.074,.088,.009),(.560,.099,.075,.087,.012),(.518,.099,.068,.080,.011),(.476,.099,.072,.083,.008),(.415,.100,.066,.077,.005),(.366,.100,.070,.081,.011),(.330,.100,.066,.075,.011),(.292,.100,.064,.071,.003)]
yj=lambda z: .004 if z>.6 else -.004 if z>.46 else .008
for c,m in COTES:
    jambe=lambda p: melange(-p.z,[("Cuisse."+c,-GENOU.z),("Tibia."+c,None)],.05)
    pj=lambda p: jambe(p) if p.z<.89 else {"Cuisse."+c:.5,"Bassin":.5}
    tissu(corps,[rond((x*m,yj(z),z),X*m,DEVANT,a,b,8,.92) for z,x,a,b,_ in JA],"Pantalon",pj,lambda i,k:JA[i][4],True,(True,True),29+(c=="D")*4,None,lambda i:(0,.004,.016,.018,.012,.013,.013,.012,.012,.012,.010,.008,0)[i])
    J=lambda z,a,b,y=.012: rond((.1*m,y,z),X*m,DEVANT,a,b,8,.88)
    corps.anneaux([J(.300,.062,.070),J(.306,.071,.079),J(.262,.070,.078),J(.255,.063,.070),J(.180,.056,.062,.016),J(.115,.054,.064,.012),J(.07,.052,.068,.008)][::-1],lambda p:"CuirFonce" if p.z>.258 else "Cuir","Tibia."+c)
    pied="Pied."+c
    def coupe(y,w,h,bas): return [Vector((.1*m+s*w*k,y,z)) for s,k,z in ((-1,1,bas),(-1,1,bas+(h-bas)*.5),(-1,.6,h),(1,.6,h),(1,1,bas+(h-bas)*.5),(1,1,bas))]
    corps.anneaux([coupe(*q,.026) for q in ((.088,.036,.100),(.062,.048,.135),(-.02,.052,.140),(-.062,.053,.112),(-.112,.056,.086),(-.165,.052,.072),(-.200,.036,.052))],"Cuir",pied)
    corps.anneaux([[Vector((.1*m+s*w,y,z)) for s,z in ((-1,0),(-1,.032),(1,.032),(1,0))] for y,w in ((.096,.034),(.07,.052),(-.03,.055),(-.11,.060),(-.172,.055),(-.208,.036))],"Semelle",pied)
    prisme(corps,[(.1*m-.047,-.118,.030),(.1*m+.047,-.118,.030),(.1*m+.036,-.112,.088),(.1*m-.036,-.112,.088)],(0,-.012,-.004),"CuirFonce",pied)
    for z in (.225,.155): corps.anneaux([J(z-.011,.060,.067,.013),J(z-.009,.064,.071,.013),J(z+.009,.066,.073,.013),J(z+.011,.061,.069,.013)],"CuirFonce","Tibia."+c)

# ---------- Tête : une colonne par arête, du milieu du visage vers l'arrière ----------
R=[[(0,-.046,1.538),(.013,-.044,1.538),(.027,-.030,1.545),(.037,-.004,1.556),(.041,.022,1.560),(.031,.050,1.562),(0,.060,1.562)],
   [(0,-.0885,1.549),(.0175,-.0835,1.548),(.038,-.054,1.566),(.056,-.014,1.592),(.0605,.022,1.602),(.047,.070,1.602),(0,.090,1.602)],
   [(0,-.0985,1.6165),(.021,-.0915,1.620),(.0475,-.0705,1.6225),(.0675,-.024,1.632),(.071,.020,1.634),(.056,.081,1.636),(0,.101,1.636)],
   [(0,-.0905,1.671),(.0185,-.0830,1.6735),(.049,-.0705,1.6735),(.0705,-.026,1.674),(.074,.020,1.674),(.060,.087,1.676),(0,.107,1.676)],
   [(0,-.0960,1.6865),(.020,-.0995,1.6845),(.0515,-.0825,1.6895),(.0715,-.033,1.692),(.075,.020,1.692),(.061,.089,1.692),(0,.109,1.692)],
   [(0,-.0905,1.738),(.021,-.0875,1.738),(.047,-.068,1.738),(.067,-.026,1.738),(.071,.020,1.738),(.058,.084,1.738),(0,.103,1.738)],
   [(0,-.055,1.782),(.016,-.053,1.782),(.034,-.038,1.782),(.048,-.012,1.782),(.050,.020,1.782),(.040,.060,1.782),(0,.075,1.782)]]
som=[]
for a in R: som+=[Vector(p) for p in a]+[Vector((-x,y,z)) for x,y,z in a[-2:0:-1]]
F,MF=[],[]
for i in range(len(R)-1):
    for k in range(12):
        F.append((i*12+k,i*12+(k+1)%12,(i+1)*12+(k+1)%12,(i+1)*12+k)); c=min(k,11-k); MF.append("Barbe" if i<2 and c<3 else "Peau")
F+=[tuple(range(12))[::-1],tuple((len(R)-1)*12+k for k in range(12))]; MF+=["Barbe","Peau"]
cen=[(sum((som[i] for i in f),Vector())/len(f),g) for f,g in zip(F,MF)]
tete.ajoute(som,F,lambda c:min(cen,key=lambda q:(q[0]-c).length_squared)[1],"Tete")
solide(tete,[(0,-.0935,1.680),(0,-.1165,1.6300),(.0165,-.0925,1.6265),(-.0165,-.0925,1.6265),(0,-.0985,1.6090),(.0085,-.0885,1.677),(-.0085,-.0885,1.677),(0,-.080,1.65)],[(0,5,1),(5,2,1),(0,1,6),(6,1,3),(1,2,4),(1,4,3),(0,7,5),(5,7,2),(0,6,7),(6,3,7),(2,7,4),(3,4,7)],"Peau","Tete")
for m in (-1,1):
    a,b,c=Vector((.021*m,-.0915,1.620)),Vector((.0475*m,-.0705,1.6225)),Vector((.0185*m,-.0830,1.6735)); n=(b-a).cross(c-a).normalized(); n=n if n.y<0 else -n; o=Vector((.0325*m,0,1.6575)); o.y=a.y-((o.x-a.x)*n.x+(o.z-a.z)*n.z)/n.y
    u=Vector((1,0,0)); u=(u-n*u.dot(n)).normalized(); v=n.cross(u); o.y=min(o.y,-.0815); n=Vector((m*.22,-.97,-.02)).normalized(); u=Vector((1,0,0)); u=(u-n*u.dot(n)).normalized(); v=n.cross(u); d=[o+u*.0076*math.cos(t*math.pi/5)+v*.0080*math.sin(t*math.pi/5)-n*.006 for t in range(10)]
    prisme(tete,d,n*.0085,"Oeil","Tete")
    ys=lambda x: -(.0995-.0170*max(0,(x-.02)/.0315)) if x>.02 else -.0985
    s=[(.0125,1.6825),(.0135,1.6915),(.036,1.7035),(.058,1.6985),(.037,1.6945)]; prisme(tete,[(m*x,(ys(x) if x<.052 else -.074)+.010,z) for x,z in s],(m*.001,-.0145,0),"Sourcil","Tete")
    e=[(.069,-.004,1.632),(.070,-.012,1.662),(.071,-.004,1.690),(.072,.014,1.690),(.071,.012,1.655)]; g=[(.079,.004,1.628),(.090,-.002,1.660),(.094,.010,1.696),(.092,.026,1.692),(.084,.020,1.655)]
    solide(tete,[(m*x,y,z) for x,y,z in e+g],[tuple(range(5)),tuple(range(9,4,-1))]+[(i,(i+1)%5,5+(i+1)%5,5+i) for i in range(5)],"Peau","Tete")
tete.anneaux([rond((0,y,z),X,DEVANT,r,r,8) for z,y,r in ((1.42,.02,.056),(1.50,.016,.052),(1.585,.014,.049))],"Peau",lambda p: melange(p.z,[("Poitrine",1.48),("Cou",1.56),("Tete",None)],.03))
# Cheveux : une masse anguleuse, plus haute sur sa gauche, puis des pointes
h=random.Random(8)
HZ=[[1.742,1.744,1.722,1.690,1.690,1.625,1.592],[1.766,1.768,1.752,1.728,1.716,1.680,1.662],[1.803,1.803,1.796,1.782,1.768,1.748,1.738],[1.832,1.833,1.828,1.820,1.812,1.800,1.796]]
HR=[(.0785,.1045),(.0885,.1185),(.0845,.1130),(.0600,.0800)]; som=[]
for i in range(4):
    for k in range(12):
        a=2*math.pi*k/12; q=min(k,12-k); j=.0045 if (i+k)%2==0 else -.0035; j=0 if i==0 else j; g=.006*(math.sin(a)>0.2)*(i in(1,2))
        som.append(Vector((math.sin(a)*(HR[i][0]+j),.010-math.cos(a)*(HR[i][1]+j),HZ[i][q]+g+(h.uniform(-.003,.003) if i else 0))))
som.append(Vector((.012,.004,1.848))); F=[]
for i in range(3):
    for k in range(12):
        a,b,c,d=i*12+k,i*12+(k+1)%12,(i+1)*12+(k+1)%12,(i+1)*12+k; F+=[(a,b,c),(a,c,d)] if (i+k)%2==0 else [(a,b,d),(b,c,d)]
F+=[(36+k,36+(k+1)%12,48) for k in range(12)]+[tuple(range(12))[::-1]]
solide(tete,som,F,"Cheveux","Tete")
def pointe(a,b,c,t):
    """Éclat de cheveux : base en triangle, pointe t."""
    solide(tete,[a,b,c,t],[(0,2,1),(0,1,3),(1,2,3),(2,0,3)],"Cheveux","Tete")
for q in (((-.040,-.098,1.776),(.014,-.112,1.782),(-.010,-.092,1.760),(-.022,-.112,1.712)),      # mèche sur le front
          ((-.004,-.104,1.758),(.046,-.090,1.768),(.024,-.100,1.806),(.078,-.104,1.758)),         # frange balayée vers sa gauche
          ((.020,-.090,1.785),(.064,-.066,1.775),(.050,-.050,1.815),(.098,-.078,1.806)),
          ((-.020,-.108,1.768),(.030,-.106,1.764),(.012,-.106,1.806),(.040,-.126,1.752)),
          ((-.058,-.082,1.764),(-.018,-.106,1.766),(-.036,-.080,1.800),(-.062,-.110,1.744)),
          ((.066,-.050,1.765),(.082,-.008,1.752),(.070,-.030,1.795),(.104,-.040,1.752)),((-.068,-.046,1.762),(-.083,-.004,1.752),(-.070,-.026,1.792),(-.104,-.030,1.742)),
          ((.074,.010,1.76),(.076,.050,1.75),(.066,.03,1.79),(.103,.052,1.742)),((-.074,.010,1.76),(-.076,.050,1.75),(-.066,.03,1.79),(-.102,.050,1.738)),
          ((-.03,.100,1.76),(.03,.102,1.76),(0,.09,1.80),(.010,.142,1.744)),((.02,.092,1.70),(.058,.078,1.70),(.04,.09,1.735),(.052,.122,1.682)),((-.02,.092,1.70),(-.058,.078,1.70),(-.04,.09,1.735),(-.050,.120,1.684)),
          ((-.02,.092,1.63),(.03,.092,1.63),(0,.1,1.665),(.004,.112,1.592)),((-.02,.02,1.832),(.03,.03,1.832),(.0,-.02,1.838),(.02,.085,1.852))): pointe(*q)
for m in (-1,1): solide(tete,[(m*.0685,-.040,1.735),(m*.0735,-.012,1.735),(m*.0765,-.014,1.690),(m*.0740,-.036,1.695),(m*.0715,-.020,1.640),(m*.066,-.024,1.70)],[(0,1,2,3),(3,2,4),(0,5,1),(0,3,5),(1,5,2),(3,4,5),(2,5,4)],"Cheveux","Tete")
for i,p in enumerate(tete.som):
    k=1+.07*max(0,min(1,(p.z-1.5)/.05)); tete.som[i]=Vector((p.x*k,.01+(p.y-.01)*k,1.55+(p.z-1.55)*k if p.z>1.55 else p.z))
ob_corps, ob_tete = corps.fini(sq), tete.fini(sq)
if __name__ == "__main__":
    bpy.ops.object.select_all(action="DESELECT")
    for o in (sq, ob_corps, ob_tete): o.select_set(True)
    bpy.context.view_layer.objects.active = sq
    bpy.ops.export_scene.fbx(filepath=os.path.join(SORTIE, "Elias.fbx"), use_selection=True, object_types={"ARMATURE", "MESH"}, apply_unit_scale=True, apply_scale_options="FBX_SCALE_ALL",
        axis_forward="-Z", axis_up="Y", mesh_smooth_type="FACE", bake_anim=False, add_leaf_bones=False, use_armature_deform_only=False)
    enregistre("elias")
