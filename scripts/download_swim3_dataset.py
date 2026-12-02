import os
import re
import zipfile
from pathlib import Path

import requests

URL = (
    "https://api.github.com/repos/"
    "Burhan-Ahmed/SWiM3-Dataset/zipball/main"
)

PROJECT_DIR = Path(__file__).resolve().parent.parent
DOWNLOAD_DIR = PROJECT_DIR / "data" / "raw" / "SWiM3"
ZIP_PATH = DOWNLOAD_DIR / "SWiM3_dataset.zip"
TEMP_PATH = DOWNLOAD_DIR / "SWiM3_dataset.zip.part"

CHUNK_SIZE = 1024 * 1024


def verify_zip(path):
    try:
        with zipfile.ZipFile(path, "r") as archive:
            bad_file = archive.testzip()
            if bad_file:
                raise RuntimeError(
                    f"Corrupt file inside ZIP: {bad_file}"
                )
    except zipfile.BadZipFile as exc:
        raise RuntimeError("Downloaded file is not a valid ZIP archive.") from exc


def finalize_download():
    print("\nChecking ZIP integrity...")
    verify_zip(TEMP_PATH)
    os.replace(TEMP_PATH, ZIP_PATH)
    print("ZIP integrity: OK")
    print(f"Saved to: {ZIP_PATH}")


def download_dataset():
    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

    # Recover if a complete ZIP remained under the temporary name.
    if TEMP_PATH.exists() and zipfile.is_zipfile(TEMP_PATH):
        print("A completed temporary ZIP was found.")
        finalize_download()
        return

    downloaded = TEMP_PATH.stat().st_size if TEMP_PATH.exists() else 0

    while True:
        headers = {"User-Agent": "WasteDetectionResearch/1.0"}

        if downloaded:
            headers["Range"] = f"bytes={downloaded}-"

        print("Starting SWiM3 dataset download...")
        print(f"Destination: {ZIP_PATH}")
        if downloaded:
            print(f"Resuming from: {downloaded / (1024 ** 2):.2f} MB")

        with requests.get(
            URL,
            headers=headers,
            stream=True,
            timeout=(30, 120),
            allow_redirects=True,
        ) as response:

            # Handle a server response saying the requested range is invalid.
            if response.status_code == 416 and downloaded:
                match = re.fullmatch(
                    r"bytes \*/(\d+)",
                    response.headers.get("Content-Range", "").strip(),
                )

                if match and downloaded == int(match.group(1)):
                    finalize_download()
                    return

                print("Resume position is invalid; restarting download.")
                TEMP_PATH.unlink(missing_ok=True)
                downloaded = 0
                continue

            if response.status_code == 206:
                match = re.fullmatch(
                    r"bytes (\d+)-(\d+)/(\d+|\*)",
                    response.headers.get("Content-Range", "").strip(),
                )

                if not match:
                    raise RuntimeError("Invalid or missing Content-Range header.")

                start, end = int(match.group(1)), int(match.group(2))
                total = None if match.group(3) == "*" else int(match.group(3))

                if start != downloaded or end < start:
                    raise RuntimeError("Server returned an unexpected byte range.")

                mode = "ab" if downloaded else "wb"
                expected_bytes = end - start + 1

            elif response.status_code == 200:
                mode = "wb"
                downloaded = 0
                content_length = response.headers.get("Content-Length")
                total = int(content_length) if content_length else None
                expected_bytes = total

            else:
                response.raise_for_status()
                raise RuntimeError(
                    f"Unexpected HTTP status: {response.status_code}"
                )

            response.raise_for_status()

            received = 0

            with open(TEMP_PATH, mode) as file:
                for chunk in response.iter_content(chunk_size=CHUNK_SIZE):
                    if not chunk:
                        continue

                    file.write(chunk)
                    received += len(chunk)
                    downloaded += len(chunk)

                    if total:
                        percent = downloaded / total * 100
                        print(
                            f"\rDownloaded: {percent:.1f}% "
                            f"({downloaded / (1024 ** 2):.1f} MB)",
                            end="",
                        )
                    else:
                        print(
                            f"\rDownloaded: {downloaded / (1024 ** 2):.1f} MB",
                            end="",
                        )

            if expected_bytes is not None and received != expected_bytes:
                raise RuntimeError(
                    f"Incomplete response: received {received} bytes, "
                    f"expected {expected_bytes} bytes. "
                    "The partial file has been preserved for resuming."
                )

            if total is not None and TEMP_PATH.stat().st_size != total:
                raise RuntimeError(
                    "Downloaded file size does not match the expected total."
                )

        break

    finalize_download()


if __name__ == "__main__":
    download_dataset()
