from app.engine.binary import BinaryFile


class BinaryScanner:

    def __init__(self, path):
        self.binary = BinaryFile(path)

    def search_ascii(self, keyword):

        if isinstance(keyword, str):
            keyword = keyword.encode("ascii", errors="ignore")

        data = self.binary.data[:]
        data_lower = data.lower()
        keyword_lower = keyword.lower()

        start = 0

        while True:

            pos = data_lower.find(keyword_lower, start)

            if pos == -1:
                break

            end = pos

            while (
                end < len(data)
                and 32 <= data[end] <= 126
            ):
                end += 1

            text = data[pos:end].decode(
                "ascii",
                errors="ignore"
            )

            yield pos, text

            start = pos + 1

    def read_hex(self, offset, size=4):

        data = self.binary.read(offset, size)

        return " ".join(f"{b:02X}" for b in data)

    def close(self):

        self.binary.close()