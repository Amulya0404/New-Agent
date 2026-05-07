import random
import json
from datetime import datetime
from typing import List, Dict, Any

class AIAgent:
    """Base class for AI Agents"""
    def __init__(self, name: str, role: str, skills: List[str]):
        self.name = name
        self.role = role
        self.skills = skills
        self.memory = []
        self.tasks_completed = 0
    
    def execute_task(self, task: str) -> Dict[str, Any]:
        """Execute a task and return result"""
        result = {
            "agent": self.name,
            "role": self.role,
            "task": task,
            "status": "completed",
            "timestamp": datetime.now().isoformat(),
            "response": self.process_task(task)
        }
        self.memory.append(result)
        self.tasks_completed += 1
        return result
    
    def process_task(self, task: str) -> str:
        """Process task based on agent role"""
        raise NotImplementedError

class AnalystAgent(AIAgent):
    """Agent specialized in data analysis"""
    def __init__(self):
        super().__init__(
            name="Analyst",
            role="Data Analyst",
            skills=["analysis", "reporting", "insights", "statistics"]
        )
    
    def process_task(self, task: str) -> str:
        insights = [
            f"📊 Key Insight 1: {task} shows significant growth patterns",
            f"📈 Key Insight 2: Market trends indicate {random.choice(['expansion', 'consolidation', 'transformation'])}",
            f"💡 Key Insight 3: Data quality score: {random.randint(75, 99)}%",
            f"🎯 Recommendation: Focus on {random.choice(['optimization', 'innovation', 'scaling'])}",
        ]
        return "\n".join(insights)

class CreativeAgent(AIAgent):
    """Agent specialized in creative tasks"""
    def __init__(self):
        super().__init__(
            name="Creator",
            role="Creative Director",
            skills=["design", "content", "strategy", "innovation"]
        )
    
    def process_task(self, task: str) -> str:
        ideas = [
            f"🎨 Creative Concept 1: Develop a unique brand narrative around '{task}'",
            f"✨ Creative Concept 2: Multi-channel content strategy emphasizing {random.choice(['authenticity', 'innovation', 'engagement'])}",
            f"🎬 Creative Concept 3: Visual storytelling approach with {random.choice(['modern', 'vintage', 'minimalist'])} aesthetics",
            f"💬 Message Strategy: Focus on {random.choice(['emotional connection', 'value proposition', 'community building'])}",
        ]
        return "\n".join(ideas)

class PlannerAgent(AIAgent):
    """Agent specialized in planning and strategy"""
    def __init__(self):
        super().__init__(
            name="Planner",
            role="Strategic Planner",
            skills=["planning", "strategy", "forecasting", "optimization"]
        )
    
    def process_task(self, task: str) -> str:
        plan_steps = [
            f"📋 Phase 1 (Week 1-2): Research and assessment for '{task}'",
            f"🔧 Phase 2 (Week 3-4): Development and prototyping",
            f"🧪 Phase 3 (Week 5-6): Testing and refinement",
            f"🚀 Phase 4 (Week 7-8): Launch and monitoring",
            f"📊 Phase 5 (Ongoing): Measurement and optimization",
        ]
        return "\n".join(plan_steps)

class DeveloperAgent(AIAgent):
    """Agent specialized in technical development"""
    def __init__(self):
        super().__init__(
            name="Developer",
            role="Tech Lead",
            skills=["coding", "architecture", "debugging", "optimization"]
        )
    
    def process_task(self, task: str) -> str:
        tech_stack = [
            f"💻 Architecture: Scalable microservices for '{task}'",
            f"🛠️ Tech Stack: Python, Flask, React, PostgreSQL",
            f"⚡ Performance: Optimized for {random.randint(1000, 9999)}+ concurrent users",
            f"🔒 Security: Enterprise-grade encryption and authentication",
            f"📦 Deployment: Docker containerization with Kubernetes orchestration",
        ]
        return "\n".join(tech_stack)

class AgentTeam:
    """Manages a team of AI Agents"""
    def __init__(self):
        self.agents: Dict[str, AIAgent] = {
            "analyst": AnalystAgent(),
            "creative": CreativeAgent(),
            "planner": PlannerAgent(),
            "developer": DeveloperAgent(),
        }
        self.project_history = []
    
    def get_all_agents(self) -> List[Dict[str, Any]]:
        """Get information about all agents"""
        return [
            {
                "id": agent_id,
                "name": agent.name,
                "role": agent.role,
                "skills": agent.skills,
                "tasks_completed": agent.tasks_completed
            }
            for agent_id, agent in self.agents.items()
        ]
    
    def assign_task(self, agent_id: str, task: str) -> Dict[str, Any]:
        """Assign a task to a specific agent"""
        if agent_id not in self.agents:
            return {"error": f"Agent '{agent_id}' not found"}
        
        result = self.agents[agent_id].execute_task(task)
        self.project_history.append(result)
        return result
    
    def collaborate_on_project(self, project_name: str, description: str) -> Dict[str, Any]:
        """All agents collaborate on a project"""
        project_result = {
            "project": project_name,
            "description": description,
            "timestamp": datetime.now().isoformat(),
            "team_output": {}
        }
        
        for agent_id, agent in self.agents.items():
            result = agent.execute_task(description)
            project_result["team_output"][agent_id] = {
                "agent_name": agent.name,
                "response": result["response"]
            }
            self.project_history.append(result)
        
        return project_result
    
    def get_team_stats(self) -> Dict[str, Any]:
        """Get team statistics"""
        total_tasks = sum(agent.tasks_completed for agent in self.agents.values())
        return {
            "total_agents": len(self.agents),
            "total_tasks_completed": total_tasks,
            "agents": [
                {
                    "name": agent.name,
                    "role": agent.role,
                    "tasks_completed": agent.tasks_completed
                }
                for agent in self.agents.values()
            ]
        }
