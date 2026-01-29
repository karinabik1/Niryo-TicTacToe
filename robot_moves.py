import time

APPROACH_Z = 0.03

def offset_pose(pose, dz):
    p = pose.copy()
    p[2] += dz
    return p


def place_blue_piece(robot, pick_pose, board_poses, row, col):

    drop_pose = board_poses[(row, col)]

    # pick
    robot.move_pose(*offset_pose(pick_pose, APPROACH_Z))
    robot.move_pose(*pick_pose)
    robot.grasp_with_tool()
    robot.move_pose(*offset_pose(pick_pose, APPROACH_Z))

    # place
    robot.move_pose(*offset_pose(drop_pose, APPROACH_Z))
    robot.move_pose(*drop_pose)
    robot.release_with_tool()
    robot.move_pose(*offset_pose(drop_pose, APPROACH_Z))


def robot_wins(robot):
    print("Robot won!!")
    robot.led_ring_solid([0, 0, 255])  # blue
    robot.led_ring_turn_off()



def human_wins(robot):
    print("You won!!")
    robot.led_ring_solid([255, 0, 0])  # red
    robot.led_ring_turn_off()


def tie_game(robot):
    print("It's a tie")
    robot.led_ring_rainbow()
