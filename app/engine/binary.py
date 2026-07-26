import mmap
import os


class BinaryFile:

    def __init__(self, path):

        self.path = path

        self.size = os.path.getsize(path)

        self.file = open(path, "rb")

        self.data = mmap.mmap(
            self.file.fileno(),
            0,
            access=mmap.ACCESS_READ
        )

    def read(self, offset, length):

        return self.data[offset:offset + length]

    def close(self):

        self.data.close()

        self.file.close()