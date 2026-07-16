#*Natural Language Robot Control*#
###An LLM Agent for Commanding a Simulated Turtle in ROS2###

This project demonstrates a natural language interface for controlling a simulated robot in ROS2, inspired by NASA JPL's ROSA (Robot
Operating System Agent) approach. Instead of typing raw ROS2 commands, a user types plain English instructions, and an LLM-based
agent interprets the intent and calls the appropriate ROS2 tool to move the robot.

User (natural language) → LLM Agent (LangGraph) → ROS2 Tool Call → Turtlesim Simulation → Result back to user

The simulated robot used here is Turtlesim, ROS2's built-in 2D robot simulator, chosen for its zero-setup simplicity and suitability for
live demonstration. The same architecture generalizes to real robot arms or mobile robots (e.g. TurtleBot3, MoveIt2) by swapping the
tool implementations.

