class MixinLog:
    """Миксин для логирования создания объектов в консоль."""

    def __init__(self):
        print(repr(self))
        super().__init__()

    def __repr__(self) -> str:
        """Возвращает строку вида ClassName(arg1, arg2, ...)."""
        attrs = ", ".join(repr(value) for value in self.__dict__.values())
        return f"{self.__class__.__name__}({attrs})"
