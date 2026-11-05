"""colour path of make_s78n frames as they reach assemble.py: bgr24 -> (make_s78n's encoder scale) yuv420p bt709 tv -> (assemble's decoder scale) rgb24 full. Lossless in between."""
import subprocess, numpy as np
W, H = 1080, 1920
def roundtrip_bgr_to_rgb(bgr_frames):
    enc = ['ffmpeg', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
           '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-']
    yuv = subprocess.run(enc, input=b''.join(f.tobytes() for f in bgr_frames), capture_output=True, check=True).stdout
    dec = ['ffmpeg', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{W}x{H}', '-r', '30', '-color_range', 'tv', '-colorspace', 'bt709', '-i', '-',
           '-vf', 'scale=in_color_matrix=bt709:in_range=tv:out_range=full,format=rgb24', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    rgb = subprocess.run(dec, input=yuv, capture_output=True, check=True).stdout
    return np.frombuffer(rgb, np.uint8).reshape(-1, H, W, 3)
