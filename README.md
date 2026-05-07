# 🤖 AI Agent Team Management System

A sophisticated multi-agent AI collaboration platform with a modern web interface for managing intelligent agents that work together on projects.

## 🎯 Features

- **4 Specialized AI Agents**: Analyst, Creator, Planner, and Developer
- **Modern Web UI/UX**: Beautiful, responsive interface with real-time updates
- **Task Management**: Assign tasks to individual agents or the entire team
- **Team Collaboration**: All agents work together on projects
- **Real-time Statistics**: Track agent performance and completion metrics
- **REST API**: Full API access for programmatic integration
- **Error Handling**: Comprehensive error messages and status reporting
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices

## 🚀 Quick Start

### Prerequisites
- Python 3.13+
- pip (Python package manager)

### Installation

1. **Navigate to project directory**
```bash
cd c:\Users\amuly\OneDrive\Desktop\new agent
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Running the System

1. **Start the Flask server**
```bash
python app.py
```

2. **Open in browser**
Navigate to: `http://localhost:5000`

3. **Wait for agents to initialize**
The system will display:
```
============================================================
🤖 AI AGENT TEAM SYSTEM STARTING
============================================================

✅ Agents initialized:
   - Analyst (Data Analyst)
   - Creator (Creative Director)
   - Planner (Strategic Planner)
   - Developer (Tech Lead)

📍 Server running on http://localhost:5000
============================================================
```

## 📚 User Guide

### Assigning Individual Tasks

1. Select an agent card (Analyst, Creator, Planner, or Developer)
2. Enter your task in the "Enter task..." input field
3. Click the "📤 Assign Task" button
4. The agent will process your task and display results

### Team Collaboration Projects

1. Scroll to the "🚀 Create Collaborative Project" section
2. Enter a **Project Name** (e.g., "E-Commerce Platform Development")
3. Enter a detailed **Project Description**
4. Click "✨ Start Team Collaboration"
5. Wait for all agents to process the project
6. View the results in the "📊 Team Output" section

### Viewing Statistics

- **Active Agents**: Shows the total number of initialized agents (4)
- **Tasks Completed**: Shows total tasks processed by all agents
- Updates automatically every 5 seconds

## 🤖 Agents Overview

### 📊 Analyst Agent (Data Analyst)
**Skills**: Analysis, Reporting, Insights, Statistics
**Role**: Provides data insights and analytical recommendations
**Output**: Key insights, data quality scores, optimization recommendations

### 🎨 Creator Agent (Creative Director)
**Skills**: Design, Content, Strategy, Innovation
**Role**: Generates creative concepts and marketing strategies
**Output**: Brand narratives, content strategies, visual approaches, messaging strategies

### 📋 Planner Agent (Strategic Planner)
**Skills**: Planning, Strategy, Forecasting, Optimization
**Role**: Creates project roadmaps and strategic plans
**Output**: Phased development plans with timelines and milestones

### 💻 Developer Agent (Tech Lead)
**Skills**: Coding, Architecture, Debugging, Optimization
**Role**: Provides technical architecture and implementation guidance
**Output**: System architecture, tech stack recommendations, performance metrics, security strategies

## 🔌 API Endpoints

### Get All Agents
```
GET /api/agents
```
Returns list of all available agents with their details.

### Assign Task to Agent
```
POST /api/assign-task
Content-Type: application/json

{
  "agent_id": "analyst",
  "task": "Analyze market trends"
}
```
Assigns a task to a specific agent.

### Team Collaboration
```
POST /api/project
Content-Type: application/json

{
  "project_name": "My Project",
  "description": "Project description here"
}
```
All agents collaborate on the project simultaneously.

### Get Team Statistics
```
GET /api/stats
```
Returns team statistics including total tasks completed.

### Health Check
```
GET /api/health
```
Returns server health status.

## 📁 Project Files

```
c:\Users\amuly\OneDrive\Desktop\new agent\
├── app.py                    # Flask web server
├── agents.py                 # AI Agent system implementation
├── index.html                # Web UI/UX interface
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── PROJECT_SUMMARY.md        # Detailed project documentation
```

## 🛠️ Technology Stack

**Backend:**
- Python 3.13
- Flask 3.1.3 - Web framework
- Flask-CORS 6.0.2 - Cross-origin requests
- Werkzeug 3.1.8 - WSGI utilities

**Frontend:**
- HTML5
- CSS3 (with animations)
- JavaScript (ES6+)
- AJAX for API communication

## 📊 Example Usage

### Task Assignment
```javascript
// Assign a task to the Analyst agent
fetch('http://localhost:5000/api/assign-task', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    agent_id: 'analyst',
    task: 'Analyze Q1 sales performance'
  })
})
.then(response => response.json())
.then(data => console.log(data));
```

### Team Collaboration
```javascript
// Start a collaborative project
fetch('http://localhost:5000/api/project', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    project_name: 'Mobile App Launch',
    description: 'Develop and launch a new mobile app...'
  })
})
.then(response => response.json())
.then(data => console.log(data));
```

## 🎨 UI/UX Features

- **Gradient Background**: Modern purple gradient design
- **Animated Cards**: Smooth fade-in animations for agent cards
- **Real-time Updates**: Live statistics and status messages
- **Color-coded Agents**: Different visual identities for each agent
- **Responsive Layout**: Grid-based design that adapts to screen size
- **Interactive Buttons**: Hover effects and visual feedback
- **Clear Status Messages**: Success/error notifications
- **Emoji Icons**: Visual indicators for different sections

## 🔧 Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify `app.py`:
```python
app.run(debug=True, port=5001)  # Change to different port
```

### Dependencies Installation Issues
Try upgrading pip first:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Server Won't Start
Ensure Python 3.13+ is installed:
```bash
python --version
```

## 📝 Notes

- The system uses a simple in-memory storage for agent history
- No external API keys required for basic operation
- Can be extended with real LLMs (GPT-4, Claude, etc.)
- Thread-safe architecture suitable for concurrent requests
- Debug mode enabled for development (disable in production)

## 🎓 Use Cases

1. **Project Planning** - Get comprehensive insights from all perspectives
2. **Product Development** - Coordinate marketing, design, technical, and planning
3. **Business Consulting** - Simulate a team of specialists
4. **Content Creation** - Generate diverse content simultaneously
5. **Decision Making** - Get multiple perspectives before decisions
6. **Risk Analysis** - Analyze projects from different viewpoints

## 📈 Next Steps

1. ✅ System is fully operational
2. ✅ All agents are initialized and ready
3. ✅ Web interface is live and functional
4. ✅ Test projects can be created and executed

**To explore further:**
- Try creating projects with different descriptions
- Assign tasks to individual agents
- Monitor agent performance through statistics
- Integrate with external APIs or LLMs

## 📞 Support

For issues or questions:
1. Check the `PROJECT_SUMMARY.md` for detailed documentation
2. Review the API endpoints in this README
3. Check browser console for JavaScript errors
4. Check terminal output for Python errors

## 📄 License

This project is open-source and available for educational and commercial use.

---

**Status**: ✅ Production Ready
**Last Updated**: May 7, 2026
**Version**: 1.0.0
