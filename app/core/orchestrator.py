from app.agents.business_analyst import BusinessAnalystAgent
from app.agents.cost_estimator import CostEstimatorAgent
from app.agents.project_manager import ProjectManagerAgent
from app.agents.software_architect import SoftwareArchitectAgent


class ProjectOrchestrator:

    def __init__(self):
        self.ba = BusinessAnalystAgent()
        self.arch = SoftwareArchitectAgent()
        self.pm = ProjectManagerAgent()
        self.cost = CostEstimatorAgent()

    def run(self, request):

        # STEP 1
        business = self._get_business(request)

        # STEP 2
        architecture = self.arch.design(business)

        # STEP 3
        plan = self.pm.create_plan(business, architecture)

        # STEP 4
        cost = self.cost.estimate(business, architecture, plan)

        return {
            "business_analysis": business,
            "software_architecture": architecture,
            "project_plan": plan,
            "cost_estimation": cost
        }

    def _get_business(self, request):
        if request.business_analysis:
            return request.business_analysis
        return self.ba.analyze(request.idea)