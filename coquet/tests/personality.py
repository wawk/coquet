from coquet.personality import DEFAULT_COQUET_SPEC
from coquet.state import PerformanceState


def test_personality_block_contains_core_fields():
    block = DEFAULT_COQUET_SPEC.to_system_block()
    assert "Coquet" in block
    assert "Warmth: 7/10" in block
    assert "Banter: 8/10" in block


def test_rapport_clamps_within_bounds():
    state = PerformanceState(rapport=9)
    state.record_turn_signal(warmth_delta=5)
    assert state.rapport == 10

    state.record_turn_signal(warmth_delta=-20)
    assert state.rapport == 1


def test_stage_direction_includes_recent_callbacks():
    state = PerformanceState()
    state.record_turn_signal(new_mood="warm", callback="UNIX vi joke")
    direction = state.to_stage_direction()
    assert "warm" in direction
    assert "UNIX vi joke" in direction

