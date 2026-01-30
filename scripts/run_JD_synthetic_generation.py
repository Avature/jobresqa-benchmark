"""
Job Description Synthetic Generation Script

This script generates synthetic job descriptions from deidentified job descriptions
using LLM to rephrase content while preserving career-specific details.
"""

import os
from dotenv import load_dotenv
from jinja2 import Template

from langchain_openai.chat_models import ChatOpenAI

from resources.prompts.resume_jd_generation.job_description_synthetic import (
    SYSTEM_PROMPT_JOB_DESCRIPTION_SINTHETIC,
    USER_MESSAGE_JOB_DESCRIPTION_SYNTHETIC,
)

load_dotenv()


def generate_synthetic_jd(
    job_description: str,
    model: str = "gpt-4o-mini",
    temperature: float = 0.7,
):
    """
    Generate a synthetic job description from a deidentified job description.

    Args:
        job_description: Deidentified job description text with placeholders
        model: OpenAI model name (e.g., "gpt-4o-mini", "gpt-4o")
        temperature: Temperature for generation (higher = more creative)

    Returns:
        str: Synthetic job description
    """
    llm = ChatOpenAI(
        model=model,
        temperature=temperature,
        api_key=os.getenv("OPENAI_API_KEY"),
    )

    user_message_template = Template(USER_MESSAGE_JOB_DESCRIPTION_SYNTHETIC)
    user_message = user_message_template.render(job_description=job_description)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT_JOB_DESCRIPTION_SINTHETIC},
        {"role": "user", "content": user_message},
    ]

    response = llm.invoke(messages)
    synthetic_jd = response.content

    return synthetic_jd


def run_jd_generation_example(
    job_description: str, model: str = "gpt-4o-mini", temperature: float = 0.7
):
    """
    Run a job description synthetic generation example and display results.

    Args:
        job_description: Deidentified job description with placeholders
        model: Model to use for generation
        temperature: Temperature for generation
    """
    print("\n" + "=" * 80)
    print("📄 Job Description Synthetic Generation System".center(80))
    print("=" * 80)
    print(f"\n🤖 Model: {model}")
    print(f"🌡️  Temperature: {temperature}")
    print("\n📋 Input (Deidentified Job Description):")
    print(
        f"   {job_description[:300]}..."
        if len(job_description) > 300
        else f"   {job_description}"
    )
    print("\n🔄 Generating synthetic job description...")

    synthetic_jd = generate_synthetic_jd(
        job_description=job_description,
        model=model,
        temperature=temperature,
    )

    print("\n✅ Generated Synthetic Job Description:")
    print("-" * 80)
    print(synthetic_jd)
    print("-" * 80)
    print("=" * 80 + "\n")


if __name__ == "__main__":
    deidentified_job_description = """
[COMPANY] - Senior Machine Learning Engineer

About [COMPANY]:
[COMPANY] is a leading technology company based in [CITY], [STATE], specializing in artificial intelligence and machine learning solutions. We serve clients across [COUNTRY] and internationally.

Position: Senior Machine Learning Engineer
Location: [CITY], [STATE] (Hybrid)
Department: AI Research and Development

Job Description:
We are seeking an experienced Senior Machine Learning Engineer to join our growing team at [COMPANY]. This role will be based in our [CITY] office and will report to the [POSITION] of Engineering.

Key Responsibilities:
• Design and implement scalable machine learning models for production environments
• Collaborate with cross-functional teams including data scientists, software engineers, and product managers
• Develop and maintain ML pipelines using modern frameworks (TensorFlow, PyTorch)
• Deploy models on cloud platforms ([PLATFORM], AWS, GCP)
• Mentor junior engineers and contribute to technical documentation
• Participate in code reviews and maintain high code quality standards

Required Qualifications:
• Bachelor's or Master's degree in Computer Science, Engineering, or related field from an accredited [UNIVERSITY]
• 5+ years of experience in software engineering with 3+ years focused on machine learning
• Strong proficiency in Python and ML frameworks (TensorFlow, PyTorch, scikit-learn)
• Experience with cloud platforms and containerization (Docker, Kubernetes)
• Solid understanding of ML algorithms, deep learning, and statistical modeling
• Excellent problem-solving and communication skills

Preferred Qualifications:
• Ph.D. in Machine Learning, Computer Science, or related field
• Experience with MLOps and model deployment pipelines
• Publications in top-tier ML conferences
• [CERTIFICATION] in cloud platforms

What We Offer:
• Competitive salary range: [DETAILS]
• Comprehensive health, dental, and vision insurance
• 401(k) matching program
• Flexible work arrangements
• Professional development opportunities
• Collaborative work environment at our [CITY] headquarters

Application Deadline: [DATE]

To Apply:
Please send your resume and cover letter to [EMAIL]
Visit our careers page: [COMPANY_WEBSITE]

[COMPANY] is an equal opportunity employer. We celebrate diversity and are committed to creating an inclusive environment for all employees.

Contact: [NAME], HR Manager
Phone: [PHONE]
Location: [ADDRESS], [CITY], [STATE] [ZIPCODE]
""".strip()

    run_jd_generation_example(
        job_description=deidentified_job_description,
        model="gpt-4o-mini",
        temperature=0.7,
    )
