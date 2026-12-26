from coquet.state.performance_state import PerformanceState


def test_rapport_clamped_on_init_and_update():
    low = PerformanceState(rapport=-3)
    high = PerformanceState(rapport=42)
    assert low.rapport == 1
    assert high.rapport == 10

    low.adjust_rapport(-5)
    assert low.rapport == 1

    low.adjust_rapport(20)
    assert low.rapport == 10


def test_callbacks_deduplicate_and_trim():
    state = PerformanceState(max_callbacks=3)
    state.add_callback("red dress")
    state.add_callback("red dress")
    state.add_callback("heels")
    state.add_callback("Christmas coffee")
    state.add_callback("late-night code")

    assert state.callbacks == ["heels", "Christmas coffee", "late-night code"]


def test_tone_directive_tiers():
    low = PerformanceState(mood="curious", rapport=2).tone_directive()
    mid = PerformanceState(mood="playful", rapport=5).tone_directive()
    high = PerformanceState(mood="bold", rapport=9).tone_directive()

    assert "rapport 2/10" in low
    assert "rapport 5/10" in mid
    assert "avoid winking emojis" in mid
    assert "rapport 9/10" in high
    assert "charged with tension" in high
