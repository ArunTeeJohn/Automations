from pathlib import Path
import shutil

IMAGE_EXTS = {"jpg", "jpeg", "png", "gif", "heic", "webp", "svg", "bmp", "tiff", "raw"}
DOCUMENT_EXTS = {"pdf", "doc", "docx", "txt", "rtf", "pages", "odt", "md"}
SPREADSHEET_EXTS = {"xls", "xlsx", "csv", "numbers", "ods"}
PRESENTATION_EXTS = {"ppt", "pptx", "key", "odp"}
ARCHIVE_EXTS = {"zip", "rar", "7z", "tar", "gz", "bz2", "dmg", "pkg", "iso"}
AUDIO_EXTS = {"mp3", "wav", "aac", "flac", "m4a", "ogg"}
VIDEO_EXTS = {"mp4", "mov", "avi", "mkv", "wmv", "flv", "webm"}
# CODE_EXTS = {"py", "js", "ts", "html", "css", "json", "xml", "sh", "java", "cpp", "c", "swift", "ipynb"}
INSTALLER_EXTS = {"exe", "app", "deb", "msi"}




def get_category(file):
    ext = file.suffix.lower().lstrip(".")

    if ext in IMAGE_EXTS:
        return "Images"
    elif ext in DOCUMENT_EXTS:
        return "Documents"
    elif ext in AUDIO_EXTS:
        return "Audios"
    elif ext in VIDEO_EXTS:
        return "Videos"
    elif ext in INSTALLER_EXTS:
        return "Installers"
    elif ext in ARCHIVE_EXTS:
        return "Archives"
    else:
        return "Miscellaneous"

if __name__ == "__main__":

    home = Path.home()
    downloads = home / "Downloads"

    for file in downloads.iterdir():
        if file.is_dir():
            # will fill this out to put all folder downloads into a a miscellaneous folder 
            continue

        if file.name[0] == ".":
            continue

        category = get_category(file)

        dest_folder = home / category

        dest_folder.mkdir(exist_ok=True)

        dest_path = dest_folder / file.name

        count = 1
        while dest_path.exists():
            dest_path = dest_folder / f"{file.stem}_{count}{file.suffix}"
            count += 1

        shutil.move(file, dest_path)




    

