from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from agents import AgentTeam
import os

app = Flask(__name__, template_folder='.', static_folder='.')
CORS(app)

# Initialize agent team
team = AgentTeam()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/agents', methods=['GET'])
def get_agents():
    """Get all available agents"""
    return jsonify(team.get_all_agents())

@app.route('/api/assign-task', methods=['POST'])
def assign_task():
    """Assign a task to a specific agent"""
    data = request.json
    agent_id = data.get('agent_id')
    task = data.get('task')
    
    if not agent_id or not task:
        return jsonify({'error': 'Missing agent_id or task'}), 400
    
    result = team.assign_task(agent_id, task)
    return jsonify(result)

@app.route('/api/project', methods=['POST'])
def create_project():
    """Create a project and have all agents collaborate"""
    data = request.json
    project_name = data.get('project_name')
    description = data.get('description')
    
    if not project_name or not description:
        return jsonify({'error': 'Missing project_name or description'}), 400
    
    result = team.collaborate_on_project(project_name, description)
    return jsonify(result)

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get team statistics"""
    return jsonify(team.get_team_stats())

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'AI Agent Team is running!'})

if __name__ == '__main__':
    print("=" * 60)
    print("🤖 AI AGENT TEAM SYSTEM STARTING")
    print("=" * 60)
    print("\n✅ Agents initialized:")
    for agent in team.get_all_agents():
        print(f"   - {agent['name']} ({agent['role']})")
    print(f"\n📍 Server running on http://localhost:5000")
    print("=" * 60)
    app.run(debug=True, port=5000)
