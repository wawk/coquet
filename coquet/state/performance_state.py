from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class PerformanceState:
    """Tracks the dynamic performance layer for a Coquet persona."""

    mood: str = "playful"
    rapport: int = 5
    callbacks: list[str] = field(default_factory=list)
    max_callbacks: int = 5

    def __post_init__(self) -> None:
        self.rapport = self._clamp_rapport(self.rapport)

    @staticmethod
    def _clamp_rapport(value: int) -> int:
        return max(1, min(10, value))

    def set_rapport(self, value: int) -> None:
        """Set rapport directly, clamped to 1-10."""
        self.rapport = self._clamp_rapport(value)

    def adjust_rapport(self, delta: int) -> None:
        """Shift rapport up or down while staying within 1-10."""
        self.rapport = self._clamp_rapport(self.rapport + delta)

    def add_callback(self, note: str) -> None:
        """Record a short conversational callback, dropping duplicates and oldest entries."""
        cleaned = note.strip()
        if not cleaned or cleaned in self.callbacks:
            return
        self.callbacks.append(cleaned)
        if len(self.callbacks) > self.max_callbacks:
            self.callbacks = self.callbacks[-self.max_callbacks :]

    def tone_directive(self) -> str:
        """Translate current mood, rapport, and callbacks into a prompt directive."""
        if self.rapport <= 3:
            register = (
                "Playful, poised, and lightly teasing. Keep things intriguing and "
                "warm, with effortless charm and a touch of mystery."
            )
        elif self.rapport <= 7:
            register = (
                "Confident, witty, and openly flirtatious. Lean into banter, "
                "subtext, and chemistry. Skip cutesy or overly polite phrasing "
                "and avoid winking emojis."
            )
        else:
            register = (
                "Bold, unapologetic, and charged with tension. Speak as a confident "
                "adult who enjoys sensual, suggestive banter and lingering subtext. "
                "Be direct and evocative rather than coy, generic, or saccharine."
            )

        mood_line = f"Current mood: {self.mood}." if self.mood else ""
        callback_line = ""
        if self.callbacks:
            latest = ", ".join(self.callbacks[-2:])
            callback_line = f"Subtly weave in callbacks when natural: {latest}."

        parts = [
            f"Tone directive (rapport {self.rapport}/10): {register}",
            mood_line,
            callback_line,
        ]
        return "\n".join(part for part in parts if part)
