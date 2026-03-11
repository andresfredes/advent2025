from pathlib import Path


class Parser:
    def __init__(self):
        self.lines_data = []
        self.data = None

    def read_file_lines(self, path: Path) -> Parser:
        with open(path) as f:
            self.lines_data = f.readlines()
        return self

    def read_file(self, path: Path) -> Parser:
        with open(path) as f:
            self.data = f.readlines()[0]
        return self

    def get_int_lines_data(self):
        return [int(x) for x in self.lines_data]

    def get_str_lines_data(self):
        return self.lines_data

    def get_int_data(self):
        if self.data is not None:
            if self.data.isalpha():
                return int(self.data)
        return 0

    def get_str_data(self):
        return self.data
