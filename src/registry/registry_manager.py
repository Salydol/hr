from pathlib import Path
from typing import Dict, List

import pandas as pd


class RegistryManager:
    def __init__(self):
        self.records: List[Dict] = []

    def add_record(self, record: Dict) -> None:
        self.records.append(record)

    def to_dataframe(self) -> pd.DataFrame:
        return pd.DataFrame(self.records)

    def export_excel(self, path: str) -> str:
        output = Path(path)
        output.parent.mkdir(parents=True, exist_ok=True)
        self.to_dataframe().to_excel(output, index=False)
        return str(output)
