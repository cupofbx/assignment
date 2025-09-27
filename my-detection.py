#from jetson_inference import detectNet
#from jetson_utils import videoSource, videoOutput
#import jetson.inference
#import jetson.utils

#net = detectNet("ssd-mobilenet-v2", threshold=0.5)

#image_paths=["/images/fruit_12.jpg","/images/fruit_17.jpg"]

#for path in image_paths:
#	img=jetson.utils.loadImage("")
#	detections = net.Detect(img)
#	print(f"results for {path}:")
#	for detection in detections:
#		print(detection)

import jetson.inference
import jetson.utils
import os

# 加载模型，silent模式减少日志
net = jetson.inference.detectNet("ssd-mobilenet-v2", threshold=0.5, argv=['--silent'])

# 图片路径列表
image_paths = [
    "~/jetson-inference/build/aarch64/bin/images/fruit_11.jpg",
    "~/jetson-inference/build/aarch64/bin/images/fruit_17.jpg"
]

for path in image_paths:
    # 加载图片
    abs_path=os.path.expanduser(path)
    img = jetson.utils.loadImage(abs_path)
    
    # 检测对象
    detections = net.Detect(img)
    
    print(f"\nResults for {path}:")
    for d in detections:
        print(f"-- ClassID: {d.ClassID}")
        print(f"-- Label: {net.GetClassDesc(d.ClassID)}")  # 输出类别名字
        print(f"-- Confidence: {d.Confidence:.6f}")
        print(f"-- Left: {d.Left:.3f}")
        print(f"-- Top: {d.Top:.3f}")
        print(f"-- Right: {d.Right:.3f}")
        print(f"-- Bottom: {d.Bottom:.3f}")
        print(f"-- Width: {d.Width:.3f}")
        print(f"-- Height: {d.Height:.3f}")
        print(f"-- Area: {d.Area:.0f}")
        print(f"-- Center: ({d.Center[0]:.3f}, {d.Center[1]:.3f})")

#camera = videoSource("/dev/video0") # '/dev/video0' for V4L2
#display = videoOutput("display://0") # 'my_video.mp4' for file
#while display.IsStreaming():
#img = camera.Capture()
#if img is None: # capture timeout
#continue
#detections = net.Detect(img)

#while display.IsStreaming():
#img = camera.Capture()
#if img is None: # capture timeout
#continue
#detections = net.Detect(img)
#display.Render(img)
#display.SetStatus("Object Detection | Network {:.0f} FPS".format(net.GetNetworkFPS()))
