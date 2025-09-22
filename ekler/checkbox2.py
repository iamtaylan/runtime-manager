import subprocess
import time
"""
process = subprocess.Popen(['xterm', '-hold', '-e', 'bash'])

time.sleep(5)

subprocess.call(['xdotool', 'type', '--delay', '1', 'source ~/catkin_ws/devel/setup.bash'])
subprocess.call(['xdotool', 'key', 'roslaunch revolt revolt.launch']) 
"taylan"
"""


#echo "taylan"subprocess.Popen(['xterm', '-hold', '-e', 'bash -c "roslaunch revolt revolt.launch"'])
process = subprocess.Popen(['xterm', '-hold', '-e', 'bash'])
subprocess.call(['xdotool', 'type', '--delay', '1', '"taylan"'])
subprocess.call(['xdotool', 'key', 'return']) 