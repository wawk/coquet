from dataclasses import dataclass, field


@dataclass
class PerformanceState:
    mood: str = "playful"
    rapport: int = 3               # 1-10 scale, evolves across turns
    callbacks: list[str] = field(default_factory=list)

    def clamp_rapport(self) -> None:
        self.rapport = max(1, min(10, self.rapport))

    def record_turn_signal(self, warmth_delta: int = 0, new_mood: str | None = None, callback: str | None = None) -> None:
        self.rapport += warmth_delta
        self.clamp_rapport()
        if new_mood:
            self.mood = new_mood
        if callback and callback not in self.callbacks:
            self.callbacks.append(callback)

    def to_stage_direction(self) -> str:
        recent = ", ".join(self.callbacks[-3:]) if self.callbacks else "none yet"
        return (
            f"[Stage Direction] Current mood: {self.mood} | "
            f"Rapport: {self.rapport}/10 | Recent callbacks: {recent}"
        )

