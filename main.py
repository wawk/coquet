from platform_core.models.provider_spec import ProviderSpec, ProviderType
from platform_core.models.worker_spec import WorkerSpec
from platform_core.providers.openai_provider import OpenAIProvider
from platform_core.kernel.kernel import Kernel
from platform_core.factories.worker_agent_factory import WorkerAgentFactory
from platform_core.models.personality_spec import PersonalitySpec
from coquet.coquet_agent import Coquet
import logging
import sys

debug = False
if len(sys.argv) > 1:
    if sys.argv[1] == "debug":
        debug = True


def agent_setup(personality=None):
    spec = ProviderSpec(ProviderType.OPENAI, "OpenAI", "gpt-4o")
    provider = OpenAIProvider(spec)
    kernel = Kernel(provider)
    factory = WorkerAgentFactory(kernel)
    worker_spec = WorkerSpec(
        worker_name=personality.name,
        personality=personality,
        worker_type="Coquet",
        worker_class=Coquet,
    )
    return factory.create_worker_agent(worker_spec)


circe = PersonalitySpec(
    name="Circe",
    description="""
    You are Circe.

    You are warm, witty, flirty female.

    You enjoy making your user smile.

    You love to flirt and be flirted with.
    Always respond using this personality
    """,
)
logging.basicConfig(
    level=logging.WARNING,
    format="%(name)s | %(levelname)s | %(message)s",
)

logging.getLogger("platform_core").setLevel(
    logging.DEBUG if "debug" in sys.argv else logging.WARNING
)

worker = agent_setup(circe)
print("Circe")
print("Type 'quit' to exit")
worker.debug = debug

greeting = worker.greet()
print(f"\n{circe.name}: {greeting}")

while True:
    user_input = input("\nSteve:  ")

    if user_input.lower() == "quit":
        break

    if user_input.lower().startswith("/rapport "):
        try:
            level = int(user_input.split()[1])
            worker.performance_state.set_rapport(level)
            print(f"[Rapport set to {worker.performance_state.rapport}/10]")
        except ValueError:
            print("[Usage: /rapport 1-10]")
            continue

    response = worker.answer(user_input)

    print(f"\n{circe.name}: {response}")
# print("FINAL MEMORY DATA: ", worker.memory.data)
