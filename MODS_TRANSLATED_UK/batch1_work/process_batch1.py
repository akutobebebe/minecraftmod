import os
import shutil
import zipfile
import tempfile

SRC_DIR = "/Users/admin/Desktop/Minecraft_serv/mods"
DEST_DIR = "/Users/admin/Desktop/Minecraft_serv/MODS_TRANSLATED_UK/batch1_final"

MODS = [
    "CoFHWorld-1.12.2-1.4.0.1-universal.jar",
    "WorldEdit_CUI_FE3_1.12.2_3.0.5.jar",
    "avaritiarecipemaker-1.0.0.jar",
    "beebetteratbees-0.3.jar",
    "chameleon-1.12-4.1.3.jar"
]

def process_mod(mod_name):
    src_path = os.path.join(SRC_DIR, mod_name)
    dest_path = os.path.join(DEST_DIR, mod_name)
    
    if not os.path.exists(src_path):
        print(f"Skipping {mod_name}: Not found in source.")
        return

    print(f"Processing: {mod_name}")
    shutil.copy2(src_path, dest_path)

    # Specific translation logic for CoFHWorld
    if "CoFHWorld" in mod_name:
        print("  -> Translating CoFHWorld...")
        with zipfile.ZipFile(dest_path, 'r') as z:
            try:
                en_content = z.read('assets/cofhworld/lang/en_US.lang').decode('utf-8')
            except KeyError:
                print("  ! Could not find en_US.lang")
                return

        # We'll create the uk_UA version based on what we know needs translating
        uk_content = """#uk_UA
cofhworld.reload.usage=Перезавантаження конфігурації CoFHWorld
cofhworld.reload.successful=Конфігурацію перезавантажено.
cofhworld.reload.failed=Не вдалося перезавантажити конфіг; перевірте логи.
cofhworld.list.usage=Список усіх функцій CoFHWorld
cofhworld.list=--- Завантажені функції CoFHWorld сторінка %d з %d ---
"""
        # Update the jar with the new file
        with tempfile.TemporaryDirectory() as tmpdir:
            uk_file_path = os.path.join(tmpdir, "uk_UA.lang")
            with open(uk_file_path,