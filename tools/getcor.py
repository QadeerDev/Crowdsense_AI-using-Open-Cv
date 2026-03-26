# ── ROI Selector ─────────────────────────────────────────────────────────────
# Run this script FIRST to visually pick your ROI polygon
# Click points to draw polygon → press ENTER to confirm → ESC to reset
# Outputs ready-to-paste coordinates for your main notebook
# ─────────────────────────────────────────────────────────────────────────────

import cv2
import numpy as np

# ── CONFIG ────────────────────────────────────────────────────────────────────
VIDEO_PATH   = r"C:\Users\muham\Desktop\Linked In Optimization\Week 02\People Sense\i1.mp4"
FRAME_W      = 1280
FRAME_H      = 720
SAMPLE_FRAME = 30        # which frame to use as background (skip first few)

# ── State ─────────────────────────────────────────────────────────────────────
points       = []
confirmed    = False

def draw_polygon(img, pts, in_progress=True):
    overlay = img.copy()
    if len(pts) > 0:
        for p in pts:
            cv2.circle(overlay, p, 6, (0, 255, 212), -1)
            cv2.circle(overlay, p, 6, (0, 0, 0), 1)
        if len(pts) > 1:
            cv2.polylines(overlay, [np.array(pts)], isClosed=False,
                          color=(0, 255, 212), thickness=2)
        if len(pts) > 2 and not in_progress:
            cv2.fillPoly(overlay, [np.array(pts)],
                         color=(0, 255, 212))
            cv2.addWeighted(overlay, 0.25, img, 0.75, 0, img)
            cv2.polylines(img, [np.array(pts)], isClosed=True,
                          color=(0, 255, 212), thickness=2)
            return img
    cv2.addWeighted(overlay, 0.6, img, 0.4, 0, img)
    return img

def mouse_callback(event, x, y, flags, param):
    global points
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((x, y))

# ── Extract sample frame ──────────────────────────────────────────────────────
cap = cv2.VideoCapture(VIDEO_PATH)
cap.set(cv2.CAP_PROP_POS_FRAMES, SAMPLE_FRAME)
ret, frame = cap.read()
cap.release()

if not ret:
    raise FileNotFoundError(f"Could not read frame from: {VIDEO_PATH}")

frame = cv2.resize(frame, (FRAME_W, FRAME_H))
base_frame = frame.copy()

# ── Instructions overlay ──────────────────────────────────────────────────────
def draw_instructions(img):
    h, w = img.shape[:2]
    cv2.rectangle(img, (0, h-80), (w, h), (0,0,0), -1)
    cv2.putText(img, "LEFT CLICK: add point  |  ENTER: confirm ROI  |  ESC: reset  |  Q: quit & print",
                (12, h-50), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (200,200,200), 1, cv2.LINE_AA)
    cv2.putText(img, f"Points placed: {len(points)}",
                (12, h-20), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0,255,212), 1, cv2.LINE_AA)
    return img

# ── Main loop ─────────────────────────────────────────────────────────────────
cv2.namedWindow("ROI Selector — CrowdSense-AI", cv2.WINDOW_NORMAL)
cv2.resizeWindow("ROI Selector — CrowdSense-AI", FRAME_W, FRAME_H)
cv2.setMouseCallback("ROI Selector — CrowdSense-AI", mouse_callback)

print("\n📌 ROI Selector started")
print("   Left click  : place a point")
print("   ENTER       : confirm polygon")
print("   ESC         : reset all points")
print("   Q           : quit and print coordinates\n")

while True:
    display = base_frame.copy()
    display = draw_polygon(display, points, in_progress=True)
    display = draw_instructions(display)

    # Live preview: close polygon line back to first point
    if len(points) > 2:
        cv2.line(display, points[-1], points[0],
                 (0, 255, 212), 1, cv2.LINE_AA)

    cv2.imshow("ROI Selector — CrowdSense-AI", display)
    key = cv2.waitKey(20) & 0xFF

    if key == 13:  # ENTER — confirm
        if len(points) < 3:
            print("⚠️  Need at least 3 points to form a polygon.")
        else:
            confirmed = True
            break

    elif key == 27:  # ESC — reset
        print("🔄 Reset — all points cleared.")
        points = []

    elif key == ord('q') or key == ord('Q'):
        break

cv2.destroyAllWindows()

# ── Output ────────────────────────────────────────────────────────────────────
if len(points) >= 3:
    arr_str = "np.array([\n"
    for p in points:
        arr_str += f"    [{p[0]:>5}, {p[1]:>5}],\n"
    arr_str += "])"

    print("\n" + "="*55)
    print("  ✅ ROI confirmed! Copy this into your Cell 3:")
    print("="*55)
    print(f"\nROI_POLYGON = {arr_str}\n")
    print(f"  Points : {points}")
    print(f"  Count  : {len(points)} vertices")
    print("="*55)

    # Show final confirmed polygon
    final = base_frame.copy()
    final = draw_polygon(final, points, in_progress=False)
    draw_instructions(final)
    cv2.imshow("Confirmed ROI", final)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("⚠️  No ROI selected.")