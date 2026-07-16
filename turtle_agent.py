import threading
import time
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

from langchain.tools import tool
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent

# ---------- ROS2 Node ----------
class TurtleController(Node):
    def __init__(self):
        super().__init__('turtle_llm_controller')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.pose_sub = self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)
        self.current_pose = None

    def pose_callback(self, msg):
        self.current_pose = msg

    def move(self, linear_x: float, angular_z: float, duration: float = 1.0):
        msg = Twist()
        msg.linear.x = linear_x
        msg.angular.z = angular_z
        end_time = time.time() + duration
        while time.time() < end_time:
            self.publisher.publish(msg)
            time.sleep(0.1)
        # stop after movement
        self.publisher.publish(Twist())

# ---------- Start ROS2 node in background thread ----------
rclpy.init()
turtle_node = TurtleController()

def spin_node():
    rclpy.spin(turtle_node)

spin_thread = threading.Thread(target=spin_node, daemon=True)
spin_thread.start()

# ---------- LangChain Tools ----------
@tool
def move_turtle(linear_x: float, angular_z: float, duration: float = 1.0) -> str:
    """Move the turtle robot. linear_x = forward/backward speed, angular_z = turning speed, duration in seconds."""
    turtle_node.move(linear_x, angular_z, duration)
    return f"Moved turtle with linear_x={linear_x}, angular_z={angular_z} for {duration}s"

@tool
def get_turtle_position() -> str:
    """Get the current x, y position and orientation (theta) of the turtle."""
    if turtle_node.current_pose is None:
        return "Position not available yet"
    p = turtle_node.current_pose
    return f"x={p.x:.2f}, y={p.y:.2f}, theta={p.theta:.2f}"

# ---------- LLM Agent ----------
llm = ChatGroq(model="llama-3.3-70b-versatile", groq_api_key="YOUR GROQ API KEY")
agent = create_react_agent(llm, tools=[move_turtle, get_turtle_position])

# ---------- Interactive loop ----------
print("Turtle LLM Agent ready. Type commands (e.g. 'move forward', 'turn in a circle', 'exit')")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    response = agent.invoke({"messages": [("user", user_input)]})
    print("Agent:", response["messages"][-1].content)

rclpy.shutdown()
