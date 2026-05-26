from pytubefix import YouTube
from pytubefix.cli import on_progress

print("Youtube Downloader")
url = input("URL > ")
yt = YouTube(url, on_progress_callback=on_progress)

print(("==================================="))
print("Title: ", yt.title)
print(("==================================="))
print("[1] Audio \n"
      "[2] Video")
selection = int(input("> "))

if selection == 1:
    audiofilter = yt.streams.filter(only_audio=True, file_extension="mp4")
    print(audiofilter)
    ys = audiofilter.first()
elif selection == 2:
    ys = yt.streams.get_highest_resolution()
else:
    print("Por favor selecione uma opção válida")

ys.download("./downloads")