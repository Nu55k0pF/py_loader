from py_loader import download_video_ffmpeg as dl_video

url_list = ["https://www.youtube.com/watch?v=ASO_zypdnsQ", "https://data.vod.itc.cn/?k=XZhuOp33OUoWXZoIyM0Gvm12ZM1GvmfiZMWigpeHotcUvmWIHoIgMAdypES0MocWJvOvmN7ZDvSotKcWhoV0F22NVfSqm8VRDcsWFWHWhNt52cio4vG0VXChe0RqKsOgJ1Byeb1eY6HqM14r&a=j9lvzSwiqmxmqLomopxG0SwCqSv3qSodhRkIWho7oB2svmxAymfcWYo3NMAcuY6AzS970GeGP2kmyJAtg6nkZOTXWlMoCx3oiDh4a5k"]

#download all videos in the list
i = 1
for url in url_list:
    dl_video(url, "./videos/episode{}.mp4".format(i))
    i += 1