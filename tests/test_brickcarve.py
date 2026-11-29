import pytest
import graphics.brickcarve as mod

CASES = [
    ("brk_tangent_queue", (1,)),
    ("brk_screen_subdiv", (1,)),
    ("brk_ao_radius", (1,)),
    ("brk_lod_error", (1,)),
    ("brk_shadow_pose", (1,)),
    ("brk_atlas_generation", (1,)),
    ("load_brickcarve", (1,)),
    ("build_brickcarve", (1,)),
    ("render_brickcarve", (1,)),
    ("validate_brickcarve", (1,)),
    ("metrics_brickcarve", (1,)),
    ("audit_brickcarve", (1,)),
    ("fallback_brickcarve", (1,)),
    ("determinism_brickcarve", (1,)),
    ("replay_brickcarve", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
