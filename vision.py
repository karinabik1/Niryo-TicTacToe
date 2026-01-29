import cv2
import numpy as np
from pyniryo import extract_img_workspace, PinState


# if square is blue or red 
def detect_cell_color(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    blue_lower = np.array([100, 100, 100])
    blue_upper = np.array([130, 255, 255])
    blue_mask = cv2.inRange(hsv, blue_lower, blue_upper)

    red_lower1 = np.array([0, 100, 100])
    red_upper1 = np.array([10, 255, 255])
    red_lower2 = np.array([160, 100, 100])
    red_upper2 = np.array([179, 255, 255])
    red_mask = cv2.inRange(hsv, red_lower1, red_upper1) + \
               cv2.inRange(hsv, red_lower2, red_upper2)

    total_pixels = img.shape[0] * img.shape[1]
    blue_percent = cv2.countNonZero(blue_mask) / total_pixels * 100
    red_percent = cv2.countNonZero(red_mask) / total_pixels * 100

    if blue_percent > 5:
        return 'o'
    elif red_percent > 5:
        return 'x'
    else:
        return '-' # empty


def get_board_from_camera(robot, observation_pose):
    print("\nWaiting for human (press FINISHED button)...")
    robot.move_pose(*observation_pose)

    while robot.digital_read('DI2') != PinState.HIGH:
        pass

    print("Button pressed. Capturing image...")

    img_compressed = robot.get_img_compressed()
    img = cv2.imdecode(np.frombuffer(img_compressed, np.uint8), cv2.IMREAD_COLOR)

    im_work = extract_img_workspace(img, workspace_ratio=1.0)

    h, w, _ = im_work.shape
    cell_h = h // 3
    cell_w = w // 3

    board = [['-' for _ in range(3)] for _ in range(3)]

    for r in range(3):
        for c in range(3):
            y1 = r * cell_h
            y2 = (r + 1) * cell_h
            x1 = c * cell_w
            x2 = (c + 1) * cell_w
            cell = im_work[y1:y2, x1:x2]
            board[r][c] = detect_cell_color(cell)

    print("Board:")
    for i, row in enumerate(board):
        print(i, row)

    return board
