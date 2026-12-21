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
    print("=== Code Nexus - Data Processor ===\n")
    print("Testing Numeric Processor...")
    num_pcs = NumericProcessor()
    print(f"Trying to validate input '42': {num_pcs.validate(42)}")
    print(f"Trying to validate input 'Hello': {num_pcs.validate('Hello')}")
    try:
        print("Test invalid ingestion of string 'foo' "
              "without prior validation:")
        num_pcs.ingest("foo")
    except ValueError as e:
        print(f"Got exception: {e}")
    num_list: list[int] = [1, 2, 3, 4, 5]
    print(f"Processing data: {num_list}")
    num_pcs.ingest(num_list)
    print("Extracting 3 values...")
    for i in range(3):
        idx, val = num_pcs.output()
        print(f"Numeric value {idx}: {val}")

    print("\nTesting Text Processor...")
    txt_pcs = TextProcessor()
    print(f"Trying to validate input '42': {txt_pcs.validate(42)}")
    txt_list: list[str] = ['Hello', 'Nexus', 'World']
    txt_pcs.ingest(txt_list)
    print(f"Processing data: {txt_list}")
    print("Extracting 1 value...")
    i, val = txt_pcs.output()
    print(f"Text value {i}: {val}")

    print("\nTesting Log Processor...")
    log_pcs = LogProcessor()
    print(f"Trying to validate input 'Hello': {log_pcs.validate('Hello')}")
    log_data = [{"log_level": "NOTICE", "log_message": "Connection to server"},
                {"log_level": "ERROR", "log_message": "Unauthorized access!!"}]
    print(f"Processing data: {log_data}")
    log_pcs.ingest(log_data)
    print("Extracting 2 values...")
    for i in range(2):
        idx, val = log_pcs.output()
        print(f"Log entry {idx}: {val}")


if __name__ == "__main__":
    main()
