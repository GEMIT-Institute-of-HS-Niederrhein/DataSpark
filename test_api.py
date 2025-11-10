#!/usr/bin/env python3
"""
DataSpark Demo Test Script
Tests the bio-economy evaluator API with sample ideas
"""

import requests
import json
import time
from typing import Dict, Any

# Configuration
API_URL = "http://localhost:5678/webhook/evaluate-idea"
SAMPLE_IDEAS = [
    "Develop biodegradable packaging materials from algae cultivation that can replace petroleum-based plastics in the food industry",
    "Convert agricultural residues and crop waste into bioethanol through enzymatic hydrolysis for rural energy production",
    "Create sustainable building insulation using mycelium grown on agricultural waste substrates",
    "Integrated aquaponics system combining fish farming with hydroponic vegetable production in urban settings",
    "Produce sustainable textiles using bacterial cellulose fermentation as leather alternatives"
]


def evaluate_idea(idea: str) -> Dict[str, Any]:
    """
    Send an idea to the evaluation API
    
    Args:
        idea: The bio-economy idea to evaluate
        
    Returns:
        API response as dictionary
    """
    try:
        response = requests.post(
            API_URL,
            json={"idea": idea},
            timeout=30
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}


def print_evaluation(result: Dict[str, Any]) -> None:
    """
    Pretty print evaluation results
    
    Args:
        result: Evaluation result from API
    """
    print("=" * 80)
    
    if "error" in result:
        print(f"❌ Error: {result['error']}")
        return
    
    idea = result.get("idea", "Unknown")
    print(f"Idea: {idea[:100]}...")
    print()
    
    evaluation = result.get("evaluation", {})
    
    # Overall score
    overall_score = evaluation.get("overall_score", 0)
    print(f"📊 Overall Score: {overall_score}/10")
    print()
    
    # Criteria scores
    criteria = evaluation.get("criteria_scores", {})
    if criteria:
        print("📋 Criteria Scores:")
        for criterion, score in criteria.items():
            bar = "█" * int(score) + "░" * (10 - int(score))
            print(f"  {criterion.replace('_', ' ').title():.<30} {score}/10 [{bar}]")
        print()
    
    # Strengths
    strengths = evaluation.get("strengths", [])
    if strengths:
        print("✅ Strengths:")
        for strength in strengths:
            print(f"  • {strength}")
        print()
    
    # Weaknesses
    weaknesses = evaluation.get("weaknesses", [])
    if weaknesses:
        print("⚠️  Weaknesses:")
        for weakness in weaknesses:
            print(f"  • {weakness}")
        print()
    
    # Recommendations
    recommendations = evaluation.get("recommendations", [])
    if recommendations:
        print("💡 Recommendations:")
        for rec in recommendations:
            print(f"  • {rec}")
        print()


def test_api_connection() -> bool:
    """
    Test if the API is reachable
    
    Returns:
        True if API is reachable, False otherwise
    """
    try:
        response = requests.get("http://localhost:5678", timeout=5)
        return True
    except requests.exceptions.RequestException:
        return False


def main():
    """Main test function"""
    print("🚀 DataSpark Bio-Economy Evaluator Test")
    print("=" * 80)
    print()
    
    # Check API connection
    print("Checking API connection...")
    if not test_api_connection():
        print("❌ Error: Cannot connect to n8n at http://localhost:5678")
        print("   Make sure Docker services are running: ./start.sh")
        return
    print("✅ Connected to n8n")
    print()
    
    # Test with sample ideas
    print(f"Testing with {len(SAMPLE_IDEAS)} sample ideas...")
    print()
    
    for i, idea in enumerate(SAMPLE_IDEAS, 1):
        print(f"\n{'=' * 80}")
        print(f"Test {i}/{len(SAMPLE_IDEAS)}")
        print(f"{'=' * 80}\n")
        
        print(f"Evaluating: {idea[:80]}...")
        print("⏳ Please wait...")
        
        result = evaluate_idea(idea)
        print_evaluation(result)
        
        # Wait between requests
        if i < len(SAMPLE_IDEAS):
            time.sleep(2)
    
    print("\n" + "=" * 80)
    print("✅ Testing complete!")
    print("=" * 80)


if __name__ == "__main__":
    main()
