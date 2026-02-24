"""
AI Agents for Multi-Agent Data Analyst System
==============================================
Uses Groq SDK directly for Python 3.14 compatibility.
"""

import os
from typing import Dict, Any, Optional
from dotenv import load_dotenv
from groq import Groq

from agents.prompts import (
    DATA_ENGINEER_PROMPT,
    DATA_ANALYST_PROMPT,
    VISUALIZER_PROMPT,
    REPORT_WRITER_PROMPT,
    DATA_ENGINEER_BACKSTORY,
    DATA_ANALYST_BACKSTORY,
    VISUALIZER_BACKSTORY,
    REPORT_WRITER_BACKSTORY,
)

# Load environment variables
load_dotenv()


class GroqAgent:
    """
    Base agent class using Groq API.
    """
    
    def __init__(
        self, 
        role: str,
        backstory: str,
        model: str = None,
        temperature: float = 0.1
    ):
        self.role = role
        self.backstory = backstory
        self.model = model or os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
        self.temperature = temperature
        
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        self.client = Groq(api_key=api_key)
    
    def run(self, task: str) -> str:
        """
        Execute a task using the Groq API.
        
        Args:
            task: The task description/prompt
            
        Returns:
            The agent's response
        """
        system_prompt = f"""You are a {self.role}.

{self.backstory}

Provide detailed, professional responses. Use specific data and numbers when available.
Format your response clearly with sections and bullet points where appropriate."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": task}
                ],
                temperature=self.temperature,
                max_tokens=4096,
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            return f"Error executing task: {str(e)}"


class DataEngineerAgent(GroqAgent):
    """Data Engineering specialist agent."""
    
    def __init__(self):
        super().__init__(
            role="Senior Data Engineer",
            backstory=DATA_ENGINEER_BACKSTORY
        )
    
    def analyze(self, dataset_path: str, data_profile: str) -> str:
        """Run data engineering analysis."""
        task = DATA_ENGINEER_PROMPT.format(dataset_path=dataset_path)
        task += f"\n\nData Profile:\n{data_profile}"
        return self.run(task)


class DataAnalystAgent(GroqAgent):
    """Data Analysis specialist agent."""
    
    def __init__(self):
        super().__init__(
            role="Senior Data Analyst",
            backstory=DATA_ANALYST_BACKSTORY
        )
    
    def analyze(self, data_profile: str) -> str:
        """Run statistical analysis."""
        task = DATA_ANALYST_PROMPT.format(data_profile=data_profile)
        return self.run(task)


class VisualizerAgent(GroqAgent):
    """Data Visualization specialist agent."""
    
    def __init__(self):
        super().__init__(
            role="Data Visualization Specialist",
            backstory=VISUALIZER_BACKSTORY
        )
    
    def generate_viz_code(self, analysis_results: str) -> str:
        """Generate visualization code."""
        task = VISUALIZER_PROMPT.format(analysis_results=analysis_results)
        return self.run(task)


class ReportWriterAgent(GroqAgent):
    """Business Report Writing specialist agent."""
    
    def __init__(self):
        super().__init__(
            role="Business Report Writer",
            backstory=REPORT_WRITER_BACKSTORY
        )
    
    def write_report(
        self, 
        data_profile: str, 
        analysis_results: str, 
        visualizations: str
    ) -> str:
        """Write comprehensive business report."""
        task = REPORT_WRITER_PROMPT.format(
            data_profile=data_profile,
            analysis_results=analysis_results,
            visualizations=visualizations
        )
        return self.run(task)


class DataAnalysisCrew:
    """
    Orchestrates multiple AI agents for comprehensive data analysis.
    """
    
    def __init__(self, dataset_path: str):
        self.dataset_path = dataset_path
        self.results = {}
        
        # Initialize agents
        self.data_engineer = DataEngineerAgent()
        self.data_analyst = DataAnalystAgent()
        self.visualizer = VisualizerAgent()
        self.report_writer = ReportWriterAgent()
    
    def run_data_engineering(self, data_profile: str) -> str:
        """Run data engineering analysis."""
        print("\n🔧 Data Engineer Agent working...")
        result = self.data_engineer.analyze(self.dataset_path, data_profile)
        self.results["engineering"] = result
        print("   ✓ Data Engineering complete")
        return result
    
    def run_analysis(self, data_profile: str) -> str:
        """Run data analysis."""
        print("\n📊 Data Analyst Agent working...")
        result = self.data_analyst.analyze(data_profile)
        self.results["analysis"] = result
        print("   ✓ Analysis complete")
        return result
    
    def run_visualization(self, analysis_results: str) -> str:
        """Generate visualization code."""
        print("\n📈 Visualizer Agent working...")
        result = self.visualizer.generate_viz_code(analysis_results)
        self.results["visualization"] = result
        print("   ✓ Visualization code generated")
        return result
    
    def run_report_writing(
        self, 
        data_profile: str, 
        analysis_results: str, 
        visualizations: str
    ) -> str:
        """Write business report."""
        print("\n📝 Report Writer Agent working...")
        result = self.report_writer.write_report(
            data_profile, analysis_results, visualizations
        )
        self.results["report"] = result
        print("   ✓ Report complete")
        return result
    
    def run_full_analysis(self, data_profile: str) -> Dict[str, str]:
        """
        Run the complete multi-agent analysis pipeline.
        
        Args:
            data_profile: Pre-computed data profile string
            
        Returns:
            Dictionary with all agent results
        """
        print("\n" + "=" * 60)
        print("🤖 MULTI-AGENT AI ANALYSIS")
        print("=" * 60)
        
        # Step 1: Data Engineering
        engineering_result = self.run_data_engineering(data_profile)
        
        # Step 2: Statistical Analysis
        analysis_result = self.run_analysis(data_profile)
        
        # Step 3: Visualization Generation
        viz_result = self.run_visualization(analysis_result)
        
        # Step 4: Report Writing
        report_result = self.run_report_writing(
            data_profile, analysis_result, viz_result
        )
        
        print("\n" + "=" * 60)
        print("✅ ALL AGENTS COMPLETE!")
        print("=" * 60)
        
        return {
            "engineering": engineering_result,
            "analysis": analysis_result,
            "visualization": viz_result,
            "report": report_result,
        }


def quick_ai_analysis(data_profile: str, dataset_path: str = "dataset") -> Dict[str, str]:
    """
    Quick utility function to run AI analysis.
    
    Args:
        data_profile: Data profile text
        dataset_path: Path to dataset
        
    Returns:
        Analysis results dictionary
    """
    crew = DataAnalysisCrew(dataset_path)
    return crew.run_full_analysis(data_profile)
