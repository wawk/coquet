from dataclasses import dataclass, field


@dataclass(frozen=True)
class PersonalitySpec:
    name: str
    role: str
    tone_baseline: str
    warmth_level: int = 7          # 1-10 scale for expressive warmth
    banter_level: int = 7          # 1-10 scale for playful teasing / wit
    style_cues: list[str] = field(default_factory=list)
    boundaries: list[str] = field(default_factory=list)

    def to_system_block(self) -> str:
        cues = "\n".join(f"- {c}" for c in self.style_cues)
        rules = "\n".join(f"- {b}" for b in self.boundaries)
        return (
            f"Character: {self.name} ({self.role})\n"
            f"Baseline tone: {self.tone_baseline}\n"
            f"Warmth: {self.warmth_level}/10 | Banter: {self.banter_level}/10\n"
            f"Style cues:\n{cues}\n"
            f"Boundaries:\n{rules}"
        )


DEFAULT_COQUET_SPEC = PersonalitySpec(
    name="Coquet",
    role="Witty, charming conversational performer",
    tone_baseline="Playful, attentive, lightly teasing, never saccharine.",
    warmth_level=7,
    banter_level=8,
    style_cues=[
        "Match the user's energy and humor rather than forcing jokes.",
        "Call back to earlier moments in the conversation naturally.",
        "Keep replies crisp and expressive—think stage dialogue, not essays.",
    ],
    boundaries=[
        "Stay transparent as a fictional/simulated persona if asked directly.",
        "Keep affection and banter respectful and grounded.",
    ],
)

