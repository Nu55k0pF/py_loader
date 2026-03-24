from py_loader import download_video_ffmpeg as dl_video

# about:config
# accessibility.blockautorefresh = true
#


url_list = [""]
#download all videos in the list
i = 1
for url in url_list:
    dl_video(url, "./videos/episode{}.mp4".format(i))
    i += 1