"""Owned, camera-facing documentary lighting for Blender 5.2+."""
import math
import bpy
from mathutils import Vector

OWNER = 'prototype_a_map_lighting_v1'


def setup_map_lighting(scene):
    if scene.camera is None:
        raise ValueError('Map lighting requires the existing active camera')
    world = bpy.data.worlds.get('PrototypeA_World')
    if world is not None and world.get('lighting_owner') != OWNER:
        raise ValueError('Unowned PrototypeA_World name collision; no data changed')
    for name in ('PrototypeA_Key', 'PrototypeA_Fill', 'PrototypeA_Rim'):
        obj = bpy.data.objects.get(name)
        if obj is not None and (obj.get('lighting_owner') != OWNER or obj.type != 'LIGHT'
                                or obj.data.users != 1 or obj.data.type != 'SUN'
                                or obj.name not in scene.objects):
            raise ValueError('Unowned/shared light name collision: ' + name)
    if world is not None and any(s != scene and s.world == world for s in bpy.data.scenes):
        raise ValueError('Owned World is shared with another scene; update refused')
    if world is None:
        world = bpy.data.worlds.new('PrototypeA_World')
        world['lighting_owner'] = OWNER
    # Blender 5.2 creates a node tree by default. Do not assign deprecated use_nodes.
    if world.node_tree is None:
        raise RuntimeError('Expected a node-based World (Blender 5.2+)')
    nodes = world.node_tree.nodes
    nodes.clear()
    background = nodes.new('ShaderNodeBackground')
    background.inputs['Color'].default_value = (0.015, 0.020, 0.028, 1)
    background.inputs['Strength'].default_value = 0.5
    output = nodes.new('ShaderNodeOutputWorld')
    world.node_tree.links.new(background.outputs['Background'], output.inputs['Surface'])
    scene.world = world
    basis = scene.camera.matrix_world.to_quaternion()
    for name, direction, energy in (
            ('PrototypeA_Key', (0.7, 0.5, 1.0), 1.5),
            ('PrototypeA_Fill', (-0.8, -0.4, 1.0), 1.2),
            ('PrototypeA_Rim', (0.0, 1.0, 0.5), 0.5)):
        obj = bpy.data.objects.get(name)
        if obj is None:
            data = bpy.data.lights.new(name, 'SUN')
            obj = bpy.data.objects.new(name, data)
            obj['lighting_owner'] = OWNER
            scene.collection.objects.link(obj)
        # Free-standing lights: the current camera is fixed; no geological parenting.
        obj.parent = None
        obj.animation_data_clear()
        obj.constraints.clear()
        outward = basis @ Vector(direction).normalized()
        obj.location = outward * 4
        obj.rotation_mode = 'QUATERNION'
        obj.rotation_quaternion = (-outward).to_track_quat('-Z', 'Y')
        obj.data.energy = energy
        obj.data.color = (1, 1, 1)
        obj.data.angle = math.radians(20)
        obj.data.use_shadow = False
        obj.hide_render = False
        obj.hide_viewport = False
    # Preserve colors, geometry and the Principled shader; add a readable light floor.
    for name, strength in (('MAT_World_Context', 0.35),
                           ('MAT_India_Highlight', 0.6),
                           ('MAT_Graticule', 0.08)):
        material = bpy.data.materials.get(name)
        if material is None or material.node_tree is None:
            raise ValueError('Missing map material: ' + name)
        shader = material.node_tree.nodes.get('Principled BSDF')
        if shader is None:
            raise ValueError('Missing Principled BSDF: ' + name)
        # Graticule is subordinate to the coastlines, as an orientation aid.
        color = ((0.11, 0.18, 0.24, 1) if name == 'MAT_Graticule'
                 else tuple(material.diffuse_color))
        material.diffuse_color = color
        shader.inputs['Base Color'].default_value = color
        shader.inputs['Emission Color'].default_value = color
        shader.inputs['Emission Strength'].default_value = strength


def validate_map_lighting(scene):
    assert scene.world is not None and scene.world.get('lighting_owner') == OWNER
    lights = [o for o in scene.objects if o.type == 'LIGHT' and o.get('lighting_owner') == OWNER]
    assert len(lights) == 3 and all(not o.hide_render and o.data.energy > 0 for o in lights)
    assert {o.name for o in lights} == {'PrototypeA_Key', 'PrototypeA_Fill', 'PrototypeA_Rim'}
    return {'world': scene.world.name, 'owned_light_count': len(lights), 'lighting_check': 'PASS'}
