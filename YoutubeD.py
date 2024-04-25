import tkinter as tk
from tkinter import messagebox
from pytube import YouTube
import os

class YouTubeDownloaderApp:
    def __init__(self, master):
        self.master = master
        master.title("YouTube Downloader")

        self.label = tk.Label(master, text="Enter YouTube Video Link:")
        self.label.pack()

        self.entry = tk.Entry(master, width=50)
        self.entry.pack()

        self.quality_label = tk.Label(master, text="Select Quality:")
        self.quality_label.pack()

        self.quality_var = tk.StringVar()
        self.quality_var.set("Highest")

        qualities = ["Highest", "720p", "480p", "360p", "240p"]
        self.quality_dropdown = tk.OptionMenu(master, self.quality_var, *qualities)
        self.quality_dropdown.pack()

        self.download_button = tk.Button(master, text="Download", command=self.download_video)
        self.download_button.pack()

    def download_video(self):
        url = self.entry.get()
        quality = self.quality_var.get()

        try:
            yt = YouTube(url)
            if quality == "Highest":
                stream = yt.streams.get_highest_resolution()
            else:
                stream = yt.streams.filter(res=quality).first()
                
            download_path = os.path.expanduser("~/Downloads")
            stream.download(download_path)
            messagebox.showinfo("Success", "Video downloaded successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

def main():
    root = tk.Tk()
    app = YouTubeDownloaderApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
