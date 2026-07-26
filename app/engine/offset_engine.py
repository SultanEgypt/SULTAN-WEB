import os

from app.engine.scanner import BinaryScanner


def extract_patches(lib_path, keywords, output_format):

    if not os.path.exists(lib_path):
        return "File not found."

    lib_name = os.path.basename(lib_path)

    scanner = BinaryScanner(lib_path)

    matches = []

    for keyword in keywords:

        keyword = keyword.strip()

        if not keyword:
            continue

        for offset, text in scanner.search_ascii(keyword):

            matches.append(
    (
        offset,
        text,
        scanner.read_hex(offset, 4)
    )
)

    scanner.close()

    if not matches:
        return "No matches found."

    matches.sort(key=lambda x: x[0])

    result = []

    if output_format == "PATCH_LIB":

        for offset, text, hex_data in matches:

            result.append(
                f'PATCH_LIB("{lib_name}", "0x{offset:X}", "{hex_data}"); // {text}'
            )

    elif output_format == "MemoryPatch":

        for offset, text, hex_data in matches:

            result.append(
                f'MemoryPatch::createWithHex("{hex_data}").Modify(); // {text}'
            )

    elif output_format == "WriteAddr":

        for offset, text, hex_data in matches:

            result.append(
                f'Tools::WriteAddr((void*)(0x{offset:X}), "{hex_data}"); // {text}'
            )

    else:

        return "Unknown output format."

    return "\n".join(result)