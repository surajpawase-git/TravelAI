from pathlib import Path

# Supported media extensions
MEDIA_EXTENSIONS = [
    ".jpg",
    ".jpeg",
    ".png",
    ".mp4",
    ".mov",
    ".avi",
    ".mkv"
]


def scan_media(root_folder):

    media_files = []

    print("\n===================================")
    print("TRAVEL AI MEDIA SCANNER STARTED")
    print("===================================\n")

    print(f"Scanning Folder:\n{root_folder}\n")

    # Scan all subfolders recursively
    for path in Path(root_folder).rglob("*"):

        # Check file extension
        if path.suffix.lower() in MEDIA_EXTENSIONS:

            media_files.append(str(path))

    print("===================================")
    print(f"TOTAL MEDIA FILES FOUND: {len(media_files)}")
    print("===================================\n")

    return media_files