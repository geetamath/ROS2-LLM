# 🤖 Natural Language Robot Control

Control a **ROS2 Turtlesim** robot using plain English with the power of **LLMs** and **LangGraph**. Inspired by NASA JPL's **ROSA**, this project translates natural language into ROS2 actions, allowing users to interact with robots intuitively.

## 🚀 Features
- 🗣️ Control the turtle using natural language
- 🤖 LLM-powered command understanding
- 🔄 LangGraph agent for tool calling
- 🐢 ROS2 Jazzy + Turtlesim simulation
- 🐍 Built with Python, rclpy, LangChain, and Groq (Llama 3.3 70B)

## 🏗️ Architecture

```text
User Command
      │
      ▼
LLM Agent (LangGraph)
      │
      ▼
ROS2 Tool Call
      │
      ▼
Turtlesim (ROS2)
      │
      ▼
Robot Movement
```

## 📦 Tech Stack
- ROS2 Jazzy
- Python
- LangGraph
- LangChain
- Groq (Llama 3.3 70B)
- Turtlesim

## ▶️ Quick Start

```bash
# Start Turtlesim
ros2 run turtlesim turtlesim_node

# Run the agent
python3 turtle_agent.py
```

Example commands:
- `Move forward`
- `Turn left`
- `Go in a circle`
- `Where is the turtle now?`

## 🌟 Future Work
- Voice-controlled robot commands
- TurtleBot3 integration
- MoveIt2 robot arm support
- Vision-language robot control

---

**Author:** Geeta Math  
*M.Tech Robotics & Artificial Intelligence, MSRIT*
