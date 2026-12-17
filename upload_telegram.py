import os
import sys
import json
import sqlite3

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def safe_print(text):
    try:
        print(text, flush=True)
    except UnicodeEncodeError:
        try:
            import sys as _sys
            encoded_bytes = text.encode(_sys.stdout.encoding or 'utf-8', errors='replace')
            print(encoded_bytes.decode(_sys.stdout.encoding or 'utf-8', errors='replace'), flush=True)
        except Exception:
            print(text.encode('utf-8', errors='replace').decode('utf-8', errors='replace'), flush=True)

CONFIG_FILE = "config.json"
DB_FILE = "database_konten.db"

def load_telegram_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r") as f:
                cfg = json.load(f)
            return cfg.get("telegram", {})
        except Exception:
            pass
    return {}

def get_moments_from_db(video_id):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, judul_menarik, hashtag_terbaik, deskripsi_pendek
        FROM moments WHERE video_id = ? AND (is_uploaded_tg = 0 OR is_uploaded_tg IS NULL) AND is_selected = 1
    """, (video_id,))
    rows = cursor.fetchall()

    cursor.execute("SELECT channel_video FROM videos WHERE id = ?", (video_id,))
    channel_row = cursor.fetchone()
    conn.close()

    channel_name = channel_row[0] if channel_row and channel_row[0] else ""

    return {
        str(row[0]): {
            "judul": row[1],
            "hashtag": row[2] or "#shorts #fyp #viral",
            "deskripsi": row[3] or ""
        }
        for row in rows
    }, channel_name

def mark_uploaded_tg(moment_id):
    try:
        conn = sqlite3.connect(DB_FILE, timeout=5)
        cursor = conn.cursor()
        cursor.execute("UPDATE moments SET is_uploaded_tg = 1 WHERE id = ?", (moment_id,))
        conn.commit()
        conn.close()
    except Exception as ex:
        safe_print(f"   [Peringatan] Gagal menandai status Telegram upload: {ex}")

def find_clip_files(video_id, folder="clips_output"):
    if not os.path.exists(folder):
        return []
    files = []
    for f in os.listdir(folder):
        if f.startswith(f"{video_id}_") and f.endswith(".mp4") and "_nocap" not in f and "_temp_" not in f:
            parts = f.replace(".mp4", "").split("_")
            if len(parts) >= 2:
                moment_id = parts[1]
                files.append((moment_id, os.path.join(folder, f)))
    return files

def send_single_file(api_id, api_hash, phone, session_name, file_path, caption):
    import asyncio
    from telethon import TelegramClient

    async def _send():
        client = TelegramClient(session_name, api_id, api_hash)
        try:
            await client.start(phone=phone)
            saved = await client.get_input_entity('me')
            await client.send_file(saved, file=file_path, caption=caption, force_document=True)
        finally:
            try:
                await asyncio.wait_for(client.disconnect(), timeout=10)
            except Exception:
                pass

    loop = asyncio.new_event_loop()
    try:
        loop.run_until_complete(_send())
    finally:
        loop.close()

def main():
    if len(sys.argv) < 2:
        safe_print("\n[Error] Anda belum memasukkan ID Video!")
        safe_print("Cara menjalankan: python upload_telegram.py <ID_VIDEO>")
        sys.exit(1)

    target_video_id = sys.argv[1]
    tg_cfg = load_telegram_config()

    api_id = tg_cfg.get("api_id", "")
    api_hash = tg_cfg.get("api_hash", "")
    phone = tg_cfg.get("phone", "")
    session_name = tg_cfg.get("session_name", "nurclipper_tg")

    if not api_id or not api_hash:
        safe_print("[Error] Telegram API ID atau API Hash belum dikonfigurasi!")
        safe_print("        Buka halaman Pengaturan > Telegram untuk mengisi.")
        sys.exit(1)

    safe_print("[1/3] Membaca data momen dari database...")
    dict_momen, channel_name = get_moments_from_db(target_video_id)
    if not dict_momen:
        safe_print(f"[Peringatan] Tidak ada momen yang perlu diupload ke Telegram untuk Video ID {target_video_id}.")
        sys.exit(0)

    safe_print("[2/3] Memindai file klip...")
    clip_files = find_clip_files(target_video_id)
    if not clip_files:
        safe_print(f"[Error] Tidak ada file klip ditemukan untuk Video ID {target_video_id}.")
        sys.exit(1)

    safe_print("[3/3] Memulai upload ke Telegram Saved Messages...\n")

    counter_upload = 0
    counter_fail = 0

    for moment_id, file_path in clip_files:
        if moment_id not in dict_momen:
            continue

        data_momen = dict_momen[moment_id]
        judul = data_momen["judul"]
        deskripsi_bersih = data_momen["deskripsi"].strip()
        hashtag_str = data_momen["hashtag"]

        caption = f"{judul}\n\n{deskripsi_bersih}\n\n{hashtag_str}".strip()
        if channel_name:
            caption += f"\n\nSumber: {channel_name}"

        safe_print(f"-> [{counter_upload+counter_fail+1}/{len(clip_files)}] Mengirim Momen ID {moment_id}: \"{judul}\"")

        try:
            file_size = os.path.getsize(file_path)
            safe_print(f"   Mengirim video ({file_size} bytes) ke Saved Messages...")

            send_single_file(api_id, api_hash, phone, session_name, file_path, caption)

            safe_print(f"   [Sukses] Video berhasil dikirim ke Saved Messages!")
            mark_uploaded_tg(moment_id)
            counter_upload += 1

        except Exception as e:
            err_type = type(e).__name__
            safe_print(f"   [Gagal] {err_type}: {str(e)}")
            counter_fail += 1

    if counter_upload == 0 and counter_fail == 0:
        safe_print(f"[Peringatan] Tidak ada file cocok untuk ID {target_video_id}.")
    elif counter_upload > 0:
        safe_print(f"\n[Selesai] Total {counter_upload} video berhasil dikirim ke Telegram Saved Messages!")
        if counter_fail > 0:
            safe_print(f"[Info] {counter_fail} momen gagal dikirim.")
    else:
        safe_print(f"\n[Gagal] Semua upload gagal untuk Video ID {target_video_id}.")

    if counter_fail > 0:
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except SystemExit as e:
        os._exit(e.code if isinstance(e.code, int) else 1)
    except Exception:
        os._exit(1)
    else:
        os._exit(0)
