from platform_core.agents.worker_agent import WorkerAgent
from coquet.state.performance_state import PerformanceState


from platform_core.agents.worker_agent import WorkerAgent
from coquet.state.performance_state import PerformanceState


from contextlib import contextmanager
from platform_core.agents.worker_agent import WorkerAgent
from coquet.state.performance_state import PerformanceState


class Coquet(WorkerAgent):
    def __init__(
        self,
        *args,
        performance_state: PerformanceState | None = None,
        **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.performance_state = performance_state or PerformanceState(
            mood="playful",
            rapport=5,
        )

    @contextmanager
    def _with_tone_directive(self):
        previous_instructions = self.instructions
        directive = self.performance_state.tone_directive()

        if previous_instructions:
            self.instructions = f"{previous_instructions}\n\n{directive}"
        else:
            self.instructions = directive

        try:
            yield
        finally:
            self.instructions = previous_instructions

    def greet(self) -> str:
        with self._with_tone_directive():
            return super().greet()

    def answer(self, question: str) -> str:
        with self._with_tone_directive():
            return super().answer(question)
