from fastapi import APIRouter, HTTPException

from app.models.project_request import ProjectRequest
from app.agents.code_generator import CodeGeneratorAgent
from app.agents.business_analyst import BusinessAnalystAgent
from app.agents.software_architect import SoftwareArchitectAgent
from app.agents.project_manager import ProjectManagerAgent
from app.agents.cost_estimator import CostEstimatorAgent

router = APIRouter()

# -----------------------------
# INIT AGENTS (GLOBAL SINGLETON STYLE)
# -----------------------------
ba_agent = BusinessAnalystAgent()
architect_agent = SoftwareArchitectAgent()
pm_agent = ProjectManagerAgent()
cost_agent = CostEstimatorAgent()
codegen_agent = CodeGeneratorAgent()


@router.post("/analyze")
def analyze_project(request: ProjectRequest):

    # -----------------------------
    # VALIDATION
    # -----------------------------
    if not request.idea and not request.business_analysis:
        raise HTTPException(
            status_code=400,
            detail="Provide either 'idea' or 'business_analysis'"
        )

    # -----------------------------
    # STEP 1: BUSINESS ANALYSIS
    # -----------------------------
    if request.business_analysis:
        business_output = request.business_analysis
    else:
        business_output = ba_agent.analyze(request.idea)

    # -----------------------------
    # STEP 2: ARCHITECTURE
    # -----------------------------
    architecture_output = architect_agent.design(business_output)

    # -----------------------------
    # STEP 3: PROJECT PLAN
    # -----------------------------
    project_plan_output = pm_agent.create_plan(
        business_output,
        architecture_output
    )

    # -----------------------------
    # STEP 4: COST ESTIMATION
    # -----------------------------
    cost_output = cost_agent.estimate(
        business_output,
        architecture_output,
        project_plan_output
    )
    
    
    try:
        code_output = codegen_agent.generate(
        architecture_output,
        business_output.get("project_name", "GeneratedProject")
    )
    except Exception as e:
        print("CODEGEN FAILED:", e)
        code_output = None

    # -----------------------------
    # FINAL RESPONSE
    # -----------------------------
    return {
        "business_analysis": business_output,
        "software_architecture": architecture_output,
        "project_plan": project_plan_output,
        "cost_estimation": cost_output,
        "generated_code": code_output
    }