"""Generate native Blender part inspection layout from the R0.6 kit GLB.
blender -b --python mechanics/build123d/make_blender_r06.py -- build/blower-r06/delta24
"""
from pathlib import Path
import sys,json,bpy
from mathutils import Vector
base=Path(sys.argv[sys.argv.index('--')+1]).resolve()
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(base/'kit.glb'))
bpy.context.view_layer.update()
names={3:'01 Inlet adapter',5:'02 Outlet adapter',6:'03 Mount foot A',7:'04 Mount foot B',8:'05 Pressure tap spool'}
objs={o.name:o for o in bpy.context.scene.objects if o.type=='MESH'}
assert set(objs)=={f'=>[0:1:1:{k}]' for k in names}
for k,n in names.items():
    obj=objs[f'=>[0:1:1:{k}]']
    m=obj.matrix_world.copy()
    obj.parent=None
    obj.matrix_world=m
    obj.name=n
    obj.data.name=n
    for slot in obj.material_slots:
        mat=slot.material
        if mat and mat.use_nodes:
            shader=next((x for x in mat.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
            if shader: mat.diffuse_color=shader.inputs['Base Color'].default_value[:]
for obj in list(bpy.context.scene.objects):
    if obj.type=='EMPTY':
        bpy.data.objects.remove(obj,do_unlink=True)
scene=bpy.context.scene
scene.name='R0.6 blower interface kit | separated parts'
scene.unit_settings.system='METRIC'
scene.unit_settings.length_unit='MILLIMETERS'
for obj in scene.objects: obj.select_set(False)
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active
            space.clip_start=.001
            space.shading.color_type='MATERIAL'
            space.overlay.show_floor=False
            space.overlay.show_axis_x=False
            space.overlay.show_axis_y=False
            region=space.region_3d
            region.view_location=(.05,-.035,.035)
            region.view_rotation=Vector((.45,-1,.95)).to_track_quat('Z','Y')
            region.view_distance=.51
            region.view_perspective='ORTHO'
path=base/'blower-kit.blend'
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
bpy.ops.wm.open_mainfile(filepath=str(path))
assert {o.name for o in bpy.context.scene.objects if o.type=='MESH'}==set(names.values())
report=base/'validation.json'
data=json.loads(report.read_text())
data['blender']={'version':bpy.app.version_string,'glb_imported':True,'native_reopened':True,'objects':5}
report.write_text(json.dumps(data,indent=2)+'\n')
