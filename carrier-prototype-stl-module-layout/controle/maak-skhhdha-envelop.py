#!/usr/bin/env python3
"""Generate a nominal switch envelope, not a manufacturer CAD model.

Body 6 x 6 x 3.5 mm, cylindrical stem diameter 3 mm to 17 mm above
the board, and four simplified terminal envelopes. No snap geometry, contact
detail, tolerance, actuation motion or exact terminal outline is represented.
"""
from pathlib import Path
import math

root = Path(__file__).resolve().parents[1]
output = root / 'CarrierLocal.3dshapes/SKHHDHA010_nominaal_envelop.step'
entities = []
def add(value):
    entities.append(value)
    return len(entities)
def ref(n): return '#'+str(n)
def vector(v): return '('+','.join(f'{x:.9g}' if abs(x)>1e-12 else '0.' for x in v)+')'
def point(v): return add("CARTESIAN_POINT('',"+vector(v)+')')
def direction(v):
    length = math.sqrt(sum(x*x for x in v))
    return add("DIRECTION('',"+vector([x/length for x in v])+')')

def solid(name, coords, face_defs):
    pts = [point(v) for v in coords]
    faces = []
    for indices, normal in face_defs:
        loop = add("POLY_LOOP('',("+','.join(ref(pts[i]) for i in indices)+'))')
        bound = add("FACE_OUTER_BOUND('',"+ref(loop)+",.T.)")
        a,b = coords[indices[0]],coords[indices[1]]
        norm=direction(normal);along=direction(tuple(b[i]-a[i] for i in range(3)))
        axis=add("AXIS2_PLACEMENT_3D('',"+ref(pts[indices[0]])+','+ref(norm)+','+ref(along)+')')
        plane=add("PLANE('',"+ref(axis)+')')
        faces.append(add("FACE_SURFACE('',("+ref(bound)+'),' +ref(plane)+',.T.)'))
    shell=add("CLOSED_SHELL('',("+','.join(ref(i) for i in faces)+'))')
    return add("FACETED_BREP('"+name+"',"+ref(shell)+')')

def box(name,x0,x1,y0,y1,z0,z1):
    xyz=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),
         (x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    return solid(name,xyz,[((0,3,2,1),(0,0,-1)),((4,5,6,7),(0,0,1)),
                           ((0,1,5,4),(0,-1,0)),((1,2,6,5),(1,0,0)),
                           ((2,3,7,6),(0,1,0)),((3,0,4,7),(-1,0,0))])

def cylinder(name,cx,cy,r,z0,z1,n=48):
    ring=[(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
    xyz=[(x,y,z) for z in (z0,z1) for x,y in ring]
    face_defs=[(tuple(reversed(range(n))),(0,0,-1)),(tuple(range(n,2*n)),(0,0,1))]
    for i in range(n):
        j=(i+1)%n
        dx,dy=ring[j][0]-ring[i][0],ring[j][1]-ring[i][1]
        face_defs.append(((i,j,n+j,n+i),(dy,-dx,0)))
    return solid(name,xyz,face_defs)

app=add("APPLICATION_CONTEXT('core data for automotive mechanical design processes')")
add("APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,"+ref(app)+')')
product_ctx=add("PRODUCT_CONTEXT('',"+ref(app)+",'mechanical')")
product=add("PRODUCT('SKHHDHA010_nominal_envelope','SKHHDHA010_nominal_envelope','',("+ref(product_ctx)+'))')
formation=add("PRODUCT_DEFINITION_FORMATION('','',"+ref(product)+')')
definition_ctx=add("PRODUCT_DEFINITION_CONTEXT('part definition',"+ref(app)+",'design')")
definition=add("PRODUCT_DEFINITION('design','',"+ref(formation)+','+ref(definition_ctx)+')')
shape=add("PRODUCT_DEFINITION_SHAPE('','',"+ref(definition)+')')
origin=point((0,0,0));zaxis=direction((0,0,1));xaxis=direction((1,0,0))
axis=add("AXIS2_PLACEMENT_3D('',"+ref(origin)+','+ref(zaxis)+','+ref(xaxis)+')')
body=box('nominal_body_proxy',.25,6.25,-5.25,.75,0,3.5)
stem=cylinder('nominal_stem_proxy',3.25,-2.25,1.5,3.5,17.)
tails=[box('terminal_proxy_'+str(i+1),x-.35,x+.35,y-.35,y+.35,-3.5,0)
       for i,(x,y) in enumerate(((0,0),(6.5,0),(0,-4.5),(6.5,-4.5)))]
length=add('( LENGTH_UNIT() NAMED_UNIT(*) SI_UNIT(.MILLI.,.METRE.) )')
angle=add('( NAMED_UNIT(*) PLANE_ANGLE_UNIT() SI_UNIT($,.RADIAN.) )')
solidangle=add('( NAMED_UNIT(*) SI_UNIT($,.STERADIAN.) SOLID_ANGLE_UNIT() )')
uncertainty=add("UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-07),"+ref(length)+",'distance_accuracy_value','')")
ctx=add('( GEOMETRIC_REPRESENTATION_CONTEXT(3) GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT(('+ref(uncertainty)+')) GLOBAL_UNIT_ASSIGNED_CONTEXT(('+','.join(map(ref,(length,angle,solidangle)))+")) REPRESENTATION_CONTEXT('Context','3D') )")
rep=add("FACETED_BREP_SHAPE_REPRESENTATION('',("+','.join(map(ref,[axis,body,stem,*tails]))+'),'+ref(ctx)+')')
add('SHAPE_DEFINITION_REPRESENTATION('+ref(shape)+','+ref(rep)+')')
add("PRODUCT_RELATED_PRODUCT_CATEGORY('part',$,("+ref(product)+'))')
def styled(item,rgb):
    color=add("COLOUR_RGB('',"+','.join(str(v) for v in rgb)+')')
    fc=add("FILL_AREA_STYLE_COLOUR('',"+ref(color)+')')
    fa=add("FILL_AREA_STYLE('',("+ref(fc)+'))')
    fill=add('SURFACE_STYLE_FILL_AREA('+ref(fa)+')')
    side=add("SURFACE_SIDE_STYLE('',("+ref(fill)+'))')
    use=add('SURFACE_STYLE_USAGE(.BOTH.,'+ref(side)+')')
    assignment=add('PRESENTATION_STYLE_ASSIGNMENT(('+ref(use)+'))')
    return add("STYLED_ITEM('color',("+ref(assignment)+'),'+ref(item)+')')
styles=[styled(body,(.18,.18,.18)),styled(stem,(.05,.05,.05))]+[styled(t,(.65,.65,.65)) for t in tails]
add("MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION('',("+','.join(map(ref,styles))+'),'+ref(ctx)+')')
header="""ISO-10303-21;
HEADER;
FILE_DESCRIPTION(('Nominal bounding envelope, not manufacturer CAD'),'2;1');
FILE_NAME('SKHHDHA010_nominaal_envelop.step','2026-12-01T00:00:00',('Codex'),(''),'', '', '');
FILE_SCHEMA(('AUTOMOTIVE_DESIGN'));
ENDSEC;
DATA;
"""
output.write_text(header+''.join(f'#{i}={e};\n' for i,e in enumerate(entities,1))+'ENDSEC;\nEND-ISO-10303-21;\n')
print('Created 6 x 6 x 3.5 mm body, Ø3 mm stem reaching Z=17 mm and four simplified terminals:',output)
