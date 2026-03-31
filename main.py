import customtkinter as ctk
from app.logger import get_logger

log = get_logger("main")

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

if __name__ == "__main__":
    log.info("=" * 60)
    log.info("MediaDown v3 starting")
    log.info("=" * 60)
    from app.gui import MediaDownloaderApp
    app = MediaDownloaderApp()
    app.mainloop()
    log.info("MediaDown v3 closed")
