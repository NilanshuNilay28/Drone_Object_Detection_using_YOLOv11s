import os
import cv2

# Paths
video_dir = r"C:\Users\Nilanshu Nilay\BirdvsDrones\Training_Data"
annotation_dir = r"C:\Users\Nilanshu Nilay\BirdvsDrones\annotations"
output_dir = r"C:\Users\Nilanshu Nilay\BirdvsDrones\extracted_frames"

os.makedirs(output_dir, exist_ok=True)

# Helper function to read frame indices from annotation files
def get_frame_indices(annotation_path):
    frame_indices = []
    with open(annotation_path, 'r') as f:
        for line in f:
            parts = line.strip().split()
            if parts and parts[0].isdigit():
                frame_indices.append(int(parts[0]))
    return frame_indices

# Process each video
for video_file in os.listdir(video_dir):
    video_name, ext = os.path.splitext(video_file)
    annotation_file = video_name + ".txt"
    annotation_path = os.path.join(annotation_dir, annotation_file)

    if not os.path.exists(annotation_path):
        print(f"Annotation for {video_file} not found. Skipping...")
        continue

    # Load video
    video_path = os.path.join(video_dir, video_file)
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Failed to open {video_path}")
        continue

    frame_indices = get_frame_indices(annotation_path)
    save_path = os.path.join(output_dir, video_name)
    os.makedirs(save_path, exist_ok=True)

    current_frame = 0
    saved_frames = 0
    target_set = set(frame_indices)

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        if current_frame in target_set:
            frame_filename = os.path.join(save_path, f"frame_{current_frame:05d}.jpg")
            cv2.imwrite(frame_filename, frame)
            saved_frames += 1

        current_frame += 1

    cap.release()
    print(f"Saved {saved_frames} frames from {video_file}")

print("Done.")
