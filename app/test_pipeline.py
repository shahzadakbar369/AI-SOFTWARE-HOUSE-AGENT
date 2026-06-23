from app.agents.business_analyst import BusinessAnalystAgent
from app.agents.software_architect import SoftwareArchitectAgent
from app.agents.project_manager import ProjectManagerAgent
from app.agents.cost_estimator import CostEstimatorAgent
from app.agents.code_generator import CodeGeneratorAgent



# Initialize agents
ba = BusinessAnalystAgent()
arch = SoftwareArchitectAgent()
pm = ProjectManagerAgent()
cost = CostEstimatorAgent()
code_gen = CodeGeneratorAgent()

# Input idea
idea = "Ecommerce clothing website"


# STEP 1: Business Analysis
business = ba.analyze(idea)
print("\n=== BUSINESS ANALYSIS ===")
print(business)


# STEP 2: Architecture
architecture = arch.design(business)
print("\n=== ARCHITECTURE ===")
print(architecture)


# STEP 3: Project Plan
plan = pm.create_plan(business, architecture)
print("\n=== PROJECT PLAN ===")
print(plan)


# STEP 4: Cost Estimation
cost_result = cost.estimate(business, architecture, plan)
print("\n=== COST ESTIMATION ===")
print(cost_result)