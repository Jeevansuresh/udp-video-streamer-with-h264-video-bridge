#!/usr/bin/env python3
import subprocess
import glob
import time
import os

LAPTOP_IP = "192.168.1.47"
BASE_PORT = 5000

WIDTH = 640
HEIGHT = 360
FPS = 20
BITRATE = "1000k"

FFMPEG_CMD = [
    "ffmpeg",
    "-f", "v4l2",
    "-input_format", "mjpeg",
    "-video_size", f"{WIDTH}x{HEIGHT}",
    "-framerate", str(FPS),
    "-i", None,
    "-flush_packets", "1",
    "-muxdelay", "0",
    "-c:v", "libx264",
    "-preset", "ultrafast",
    "-tune", "zerolatency",
    "-profile:v", "baseline",
    "-pix_fmt", "yuv420p",
    "-b:v", BITRATE,
    "-maxrate", BITRATE,
    "-bufsize", "500k",
    "-g", "20",
    "-keyint_min", "20",
    "-f", "mpegts",
    None
]

processes = []

video_devices = sorted(glob.glob("/dev/video*"))

print("📷 Detected cameras:")
for idx, dev in enumerate(video_devices):
    port = BASE_PORT + idx
    print(f"  {dev} → udp://{LAPTOP_IP}:{port}")

    cmd = FFMPEG_CMD.copy()
    cmd[9] = dev
    cmd[-1] = f"udp://{LAPTOP_IP}:{port}?pkt_size=1316"

    p = subprocess.Popen(cmd)
    processes.append(p)
    time.sleep(0.5)

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\n🛑 Stopping streams")
    for p in processes:
        p.terminate()
'''
chmod +x stream_all_cams.py
./stream_all_cams.py
'''