from dataclasses import dataclass, field


@dataclass
class PipelineContext:
    idea: str = None
    project_name: str = None

    business_analysis: dict = field(default_factory=dict)
    architecture: dict = field(default_factory=dict)
    project_plan: dict = field(default_factory=dict)
    cost_estimation: dict = field(default_factory=dict)

    code: dict = field(default_factory=dict)
    project_path: str = None