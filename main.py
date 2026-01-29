from pyniryo import NiryoRobot
from vision import get_board_from_camera
from game_logic import check_win, board_full, choose_move
from robot_moves import place_blue_piece, robot_wins, human_wins, tie_game

#code header 
robot = NiryoRobot('10.10.10.10')
robot.calibrate_auto()

# home pose (given/measure this before!)
HOME_POSE = [0.14, 0.0, 0.203, 0.0, 0.759, -0.001]

# observation pose (measure this before!)
OBS_POSE = [0.152, 0.011, 0.224, 1.421, 1.507, 1.41]

# blue pickup pose (measure this before!)
BLUE_PICK_POSE = [0.171, 0.107, 0.062, 0.644, 1.481, 0.589]

# getting board poses
# center of board pose (measure this before!)
CENTER_POSE = [0.247, -0.013, 0.076, 0.06, 1.304, -0.056]
DX = 0.05 # spacing
DY = 0.05 # spacing


def generate_board_poses(center_pose, dx, dy):
    board = {}
    for r in range(3):
        for c in range(3):
            pose = center_pose.copy()

            # Fix 180° rotation
            pose[0] += (1 - r) * dy   # rows
            pose[1] += (1 - c) * dx   # columns

            board[(r, c)] = pose
    return board


BOARD_POSES = generate_board_poses(CENTER_POSE, DX, DY)



# game loop
print("Starting Tic Tac Toe Game")
robot.move_pose(*HOME_POSE)


while True:
    # human:
    board = get_board_from_camera(robot, OBS_POSE)

    if check_win(board, 'x'):
        human_wins(robot)
        break

    if board_full(board):
        tie_game(robot)
        break

    # robot:
    print("Robot thinking...")

    row, col = choose_move(board)

    print(f"Robot chose: ({row}, {col})")

    place_blue_piece(robot, BLUE_PICK_POSE, BOARD_POSES, row, col)

    board[row][col] = 'o'


    if check_win(board, 'o'):
        robot_wins(robot)
        break

    if board_full(board):
        tie_game(robot)
        break

print("Game over!")
robot.move_pose(*HOME_POSE)


