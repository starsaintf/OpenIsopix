from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


interaction = read("scripts/systems/InteractionSystem.gd")
camera = read("scripts/rendering/IsometricCamera.gd")
renderer = read("scripts/rendering/IsometricRenderer.gd")
main = read("scripts/Main.gd")
docs = read("docs/DEBUGGING.md")
api_docs = read("docs/API.md")
controls = read("CONTROLS.md")

assert 'event.is_action_pressed("place_block")' in interaction
assert 'event.is_action_pressed("remove_block")' in interaction
assert "get_canvas_transform().affine_inverse()" in camera
assert "func get_focus_world_position()" in camera
assert "camera.get_focus_world_position()" in main
assert "block.block_type.get_current_frame" in renderer
assert "_has_animated_blocks" in renderer
assert "MAX_BLOCK_Z_INDEX = 4095" in renderer
assert "clampi(world_pos.x + world_pos.z + world_pos.y * 1000" in renderer
assert "CURSOR_Z_INDEX = 4096" in interaction
assert "highlight_sprite.z_index = CURSOR_Z_INDEX" in interaction
assert "QUERY mode" not in docs
assert "Torch" not in docs
assert "QUERY" not in api_docs
assert "QUERY Mode" not in controls
