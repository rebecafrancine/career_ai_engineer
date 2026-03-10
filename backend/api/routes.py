from fastapi import APIRouter

from agents.skill_agent import SkillAgent
from agents.career_agent import CareerAgent
from agents.study_agent import StudyAgent
from agents.project_agent import ProjectAgent
from agents.architecture_agent import ArchitectureAgent
from agents.decomposer_agent import DecomposerAgent
from agents.individual_plan import IndividualPlan

router = APIRouter()

skill_agent = SkillAgent()
career_agent = CareerAgent()
study_agent = StudyAgent()
project_agent = ProjectAgent()
architecture_agent = ArchitectureAgent()
decomposer_agent = DecomposerAgent()
individual_plan_pdi = IndividualPlan()


@router.post("/skill-assessment")
def skill_assessment(data: dict):

    profile = data["profile"]

    return skill_agent.run(profile)


@router.post("/career-strategy")
def career_strategy(data: dict):

    profile = data["profile"]

    return career_agent.run(profile)


@router.post("/study-plan")
def study_plan(data: dict):

    profile = data["profile"]

    return study_agent.run(profile)


@router.post("/project-generator")
def project_generator(data: dict):

    profile = data["profile"]

    return project_agent.run(profile)


@router.post("/architecture-review")
def architecture_review(data: dict):

    architecture = data["architecture"]

    return architecture_agent.run(architecture)


@router.post("/project-decomposer")
def project_decomposer(data: dict):

    project = data["project"]

    return decomposer_agent.run(project)


@router.post("/individual-plan")
def individual_plan(data: dict):

    feedback = data["feedback"]

    return individual_plan_pdi.run(feedback)