from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._saved: list[tuple[int, str]] = []
        self._next: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def _save(self, item: str) -> None:
        self._saved.append((self._next, item))
        self._next += 1

    def output(self) -> tuple[int, str]:
        if not self._saved:
            raise IndexError("Nothing to output")
        return self._saved.pop(0)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(not isinstance(x, bool) and isinstance(x, (int, float))
                       for x in data)
        return not isinstance(data, bool) and isinstance(data, (int, float))

    def ingest(self, data: int | float |
               list[int] | list[float] |
               list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, list):
            for item in data:
                self._save(str(item))
        else:
            self._save(str(data))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(isinstance(x, str) for x in data)
        return isinstance(data, str)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if isinstance(data, list):
            for item in data:
                self._save(item)
        else:
            self._save(data)


class LogProcessor(DataProcessor):
    @staticmethod
    def _is_str_dict(item: Any) -> bool:
        if not isinstance(item, dict):
            return False
        return all(isinstance(x, str) and isinstance(y, str)
                   for x, y in item.items())

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(self._is_str_dict(x) for x in data)
        return self._is_str_dict(data)

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        logs = data if isinstance(data, list) else [data]
        for log in logs:
            if "log_level" in log and "log_message" in log:
                msg: str = f"{log['log_level']}: {log['log_message']}"
            else:
                msg = ", ".join(f"{x}: {y}" for x, y in log.items())
            self._save(msg)


def main() -> None:
    pass


if __name__ == "__main__":
    main()
