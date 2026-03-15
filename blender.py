import bpy
import sys
import math
import json
import random
stl_path = sys.argv[-3]
params = json.loads(sys.argv[-2])
output_path = sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.stl_import(filepath=stl_path)
obj = bpy.context.selected_objects[0]
bpy.context.view_layer.objects.active = obj
bpy.ops.object.origin_set(type="ORIGIN_CENTER_OF_MASS")
obj.location= (0,0,0)
bpy.ops.object.select_all(action='DESELECT')
obj.select_set(True)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
max_dim = max(obj.dimensions)
obj.scale /= max_dim
bpy.context.view_layer.objects.active = obj
bpy.ops.object.origin_set(type='ORIGIN_CENTER_OF_MASS')
angle = math.radians(params["camera_angle"])
dist = params["camera_dist"]
cam_x = dist * math.cos(angle)
cam_y = dist * math.sin(angle)
bpy.ops.object.camera_add(location=(cam_x, cam_y, 2))
cam = bpy.context.object
bpy.context.scene.camera = cam
constraint = cam.constraints.new(type='TRACK_TO')
constraint.target = obj
constraint.track_axis = 'TRACK_NEGATIVE_Z'
constraint.up_axis = 'UP_Y'
bpy.ops.object.light_add(type='AREA')
light = bpy.context.object
light.location = (
    params["light_x"],
    params["light_y"],
    params["light_z"]
)
light.data.energy = params["light_intensity"]
mat = bpy.data.materials.new("metal")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Metallic"].default_value = 1
bsdf.inputs["Roughness"].default_value = params["roughness"]
obj.data.materials.append(mat)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 64
scene.render.filepath = output_path
bpy.ops.render.render(write_still=True)