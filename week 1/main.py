
import cv2

# Open input video
import os

video_path = os.path.join(os.path.dirname(__file__), "vid.mp4")
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error opening video")
    exit()

# Get video properties
fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Create output video
fourcc = cv2.VideoWriter_fourcc(*'mp4v')

out = cv2.VideoWriter(
    "output.mp4",
    fourcc,
    fps,
    (width, height)
)

frame_no = 0

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame_no += 1

    # Get timestamp in seconds
    timestamp = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000

    # Draw rectangle
    cv2.rectangle(
        frame,
        (100, 100),
        (400, 300),
        (0, 255, 0),
        2
    )

    # Display frame number
    cv2.putText(
        frame,
        f"Frame: {frame_no}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    # Display timestamp
    cv2.putText(
        frame,
        f"Time: {timestamp:.2f}s",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    # Save processed frame
    out.write(frame)

    # Show frame
    cv2.imshow("HelmetWatch", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()

print("Video processing completed!")
