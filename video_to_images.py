import cv2
import os

def video_to_images(video_path):
    # Check if video exists
    if not os.path.exists(video_path):
        print(f"❌ Video not found: {video_path}")
        return

    # Create output folder
    output_folder = "images"
    os.makedirs(output_folder, exist_ok=True)

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print(f"❌ Cannot open video: {video_path}")
        return

    # Get FPS
    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        fps = 1  # fallback safety
    frame_interval = int(fps)  # 1 frame per second

    print(f"🎞 Video FPS: {fps}")
    print("🔄 Extracting 1 frame per second...")

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print(f"📊 Total frames in video: {total_frames}")

    count = 0
    saved = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if count % frame_interval == 0:
            filename = os.path.join(output_folder, f"frame_{saved:05d}.jpg")
            cv2.imwrite(filename, frame)
            saved += 1

        count += 1

    cap.release()

    print("\n✅ Done!")
    print(f"📥 Frames read: {count}")
    print(f"📸 Frames saved: {saved}")
    print(f"📂 Images saved to: '{output_folder}'")


# ----------- USER INPUT -----------
video_path = input("📽 Enter full video path: ").strip()
video_to_images(video_path)
