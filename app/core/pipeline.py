from app.agents.business_analyst import BusinessAnalystAgent
from app.agents.software_architect import SoftwareArchitectAgent
from app.agents.project_manager import ProjectManagerAgent
from app.agents.cost_estimator import CostEstimatorAgent
from app.agents.code_generator import CodeGeneratorAgent
from app.services.file_writer import FileWriter
from app.utils.validators import validate_generated_project
from app.services.project_exporter import Exporter
from app.core.pipeline_context import PipelineContext
import time


class ProjectPipeline:
    def __init__(self):
        self.ba = BusinessAnalystAgent()
        self.arch = SoftwareArchitectAgent()
        self.pm = ProjectManagerAgent()
        self.cost = CostEstimatorAgent()
        self.codegen = CodeGeneratorAgent()
        self.writer = FileWriter()
        self.exporter = Exporter()
    # ✅ FIXED: proper instance method
    def log_step(self, name, fn):
        print(f"\n🚀 Running: {name}")
        start = time.time()

        result = fn()

        end = time.time()
        print(f"✅ Completed: {name} in {round(end - start, 2)}s")

        return result



    def run(self, idea=None, business_analysis=None):

        ctx = PipelineContext()
        ctx.idea = idea

        # STEP 1
        ctx.business_analysis = self.log_step(
            "Business Analysis",
            lambda: business_analysis if business_analysis else self.ba.analyze(idea)
        )

        ctx.project_name = ctx.business_analysis["project_name"]

        # STEP 2
        ctx.architecture = self.log_step(
            "Software Architecture",
            lambda: self.arch.design(ctx.business_analysis)
        )

        # STEP 3
        ctx.project_plan = self.log_step(
            "Project Planning",
            lambda: self.pm.create_plan(ctx.business_analysis, ctx.architecture)
        )

        # STEP 4
        ctx.cost_estimation = self.log_step(
            "Cost Estimation",
            lambda: self.cost.estimate(
                ctx.business_analysis,
                ctx.architecture,
                ctx.project_plan
            )
        )

        # STEP 5
        ctx.code = self.log_step(
            "Code Generation",
            lambda: self.codegen.generate(
                ctx.architecture,
                ctx.project_name
            )
        )

        # validation
        validate_generated_project(ctx.code)

        # STEP 6
        ctx.project_path = self.log_step(
            "Writing Files",
            lambda: self.writer.write_project(
                ctx.project_name,
                ctx.code
            )
        )

        # STEP 7
        zip_path = self.log_step(
            "Project Zipping",
            lambda: self.exporter.zip_project(ctx.project_path)
        )
        
        return self.build_final_response(ctx)

        
    def build_final_response(self, ctx):
        return {
            "project_name": ctx.project_name,
            "business_analysis": ctx.business_analysis,
            "software_architecture": ctx.architecture,
            "project_plan": ctx.project_plan,
            "cost_estimation": ctx.cost_estimation,
            "generated_code_summary": {
                "total_files": len(ctx.code.get("files", [])),
                "project_path": ctx.project_path
            },
            "zip_path": ctx.zip_path if hasattr(ctx, "zip_path") else None
        }