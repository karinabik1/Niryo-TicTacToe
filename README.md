files:
- main.py
- game_logic.py
- robot_moves.py
- vision.py

how to run:
1. make sure pose is correct for: 
BLUE_PICK_POSE = [where Ned picks up blue coins]
CENTER_POSE = [center position of board]
OBS_POSE = [where camera gets a good view of the entire board]
HOME_POSE = [where ned will go in the beginning and end (given beforehand for my purposes)]
2. run main.py


to play: 
1. human (you) go first so place red coin when prompted 
2. press finished button and make sure not to block camera after bc that will cause a shutdown
3. let robot play its turn 
4. repeat