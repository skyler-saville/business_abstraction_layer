class InMemoryEventBus:
    def __init__(self) -> None:
        self.published_events: list[object] = []

    def publish_all(self, events: list[object]) -> None:
        self.published_events.extend(events)
