"""
Resume Synthetic Generation Script

This script generates synthetic resumes from original resumes using LLM to
anonymize personal information and modify job-related details while maintaining
professional structure.
"""

import os
from dotenv import load_dotenv
from jinja2 import Template

from langchain_openai.chat_models import ChatOpenAI

from resources.prompts.resume_jd_generation.resume_generate_synthetic import (
    SYSTEM_PROMPT_GENERATE_SYNTHETIC,
    USER_MESSAGE_GENERATE_SYNTHETIC,
)

load_dotenv()


def generate_synthetic_resume(
    resume: str,
    model: str = "gpt-4o-mini",
    temperature: float = 0.7,
):
    """
    Generate a synthetic resume from an original resume.

    Args:
        resume: Original resume text
        model: OpenAI model name (e.g., "gpt-4o-mini", "gpt-4o")
        temperature: Temperature for generation (higher = more creative)

    Returns:
        str: Synthetic resume with placeholders
    """
    llm = ChatOpenAI(
        model=model,
        temperature=temperature,
        api_key=os.getenv("OPENAI_API_KEY"),
    )

    user_message_template = Template(USER_MESSAGE_GENERATE_SYNTHETIC)
    user_message = user_message_template.render(resume=resume)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT_GENERATE_SYNTHETIC},
        {"role": "user", "content": user_message},
    ]

    response = llm.invoke(messages)
    synthetic_resume = response.content

    return synthetic_resume


def run_resume_generation_example(
    resume: str, model: str = "gpt-4o-mini", temperature: float = 0.7
):
    """
    Run a resume synthetic generation example and display results.

    Args:
        resume: Original resume text
        model: Model to use for generation
        temperature: Temperature for generation
    """
    print("\n" + "=" * 80)
    print("📝 Resume Synthetic Generation System".center(80))
    print("=" * 80)
    print(f"\n🤖 Model: {model}")
    print(f"🌡️  Temperature: {temperature}")
    print("\n📋 Input (Original Resume):")
    print(f"   {resume[:300]}..." if len(resume) > 300 else f"   {resume}")
    print("\n🔄 Generating synthetic resume...")

    synthetic_resume = generate_synthetic_resume(
        resume=resume,
        model=model,
        temperature=temperature,
    )

    print("\n✅ Generated Synthetic Resume:")
    print("-" * 80)
    print(synthetic_resume)
    print("-" * 80)
    print("=" * 80 + "\n")


if __name__ == "__main__":
    deidentified_resume = """
[NAME]
Senior Data Scientist
Email: [EMAIL] | Phone: [PHONE]
LinkedIn: [LINKEDIN_PROFILE] | GitHub: [GITHUB_URL]
Location: [CITY], [STATE] [ZIPCODE]

PROFESSIONAL SUMMARY
Results-driven Senior Data Scientist with 8+ years of experience in machine learning, statistical modeling, and data analytics. Proven track record of developing and deploying ML models that drive business value. Expertise in Python, R, and cloud platforms. Led cross-functional teams at [COMPANY] and [COMPANY].

SKILLS
• Programming Languages: Python, R, SQL, Java
• ML Frameworks: TensorFlow, PyTorch, scikit-learn, XGBoost
• Cloud Platforms: AWS (SageMaker, EC2, S3), Google Cloud Platform
• Data Tools: Spark, Hadoop, Airflow, Docker, Kubernetes
• Visualization: Tableau, PowerBI, Matplotlib, Seaborn
• Languages: English (Native), Spanish (Professional), French (Conversational)

PROFESSIONAL EXPERIENCE

Senior Data Scientist | [COMPANY] | [CITY], [STATE]
[DATE] - Present
• Lead a team of 5 data scientists developing recommendation systems serving 10M+ users
• Designed and deployed deep learning models using PyTorch, improving user engagement by 35%
• Built MLOps pipelines on AWS SageMaker, reducing model deployment time from weeks to days
• Collaborated with product managers and engineers to define KPIs and success metrics
• Mentored junior data scientists and conducted technical interviews

Data Scientist | [COMPANY] | [CITY], [STATE]
[DATE] - [DATE]
• Developed predictive models for customer churn, achieving 92% accuracy and saving $2M annually
• Implemented A/B testing framework used across 15+ product teams
• Created automated data pipelines processing 500GB+ daily using Apache Spark
• Presented findings to C-level executives and stakeholders
• Won "[AWARD]" for outstanding contributions

Junior Data Analyst | [COMPANY] | [CITY], [STATE]
[DATE] - [DATE]
• Performed exploratory data analysis and statistical modeling for client projects
• Built interactive dashboards in Tableau for business intelligence reporting
• Collaborated with senior analysts on market research and forecasting models
• Automated reporting processes, reducing manual work by 60%

EDUCATION

Master of Science in Data Science | [UNIVERSITY] | [CITY], [STATE]
Graduated: [DATE]
• GPA: 3.9/4.0
• Thesis: "Deep Learning Approaches for Natural Language Processing"
• Relevant Coursework: Machine Learning, Statistical Inference, Big Data Analytics

Bachelor of Science in Computer Science | [UNIVERSITY] | [CITY], [STATE]
Graduated: [DATE]
• GPA: 3.7/4.0
• Minor in Mathematics

CERTIFICATIONS AND LICENSES
• [CERTIFICATION] (2022)
• [CERTIFICATION] (2021)
• [CERTIFICATION] (2020)

PROJECTS
• Open-source contributor to scikit-learn and pandas libraries
• Developed "ML-Toolkit" - Python package for automated feature engineering (500+ GitHub stars)
• Built real-time fraud detection system processing 10K transactions/second

AWARDS AND HONORS
• [COMPANY] [AWARD] (2019)
• [UNIVERSITY] Graduate Fellowship (2013-2015)
• Dean's List, [UNIVERSITY] (2011-2013)

VOLUNTEER EXPERIENCE
• Data Science Mentor | [ORGANIZATION] | [CITY], [STATE] (2019-Present)
• Workshop Instructor | Python for Beginners | [INSTITUTION] (2018-2020)

LANGUAGES
• English (Native)
• Spanish (Professional working proficiency)
• French (Conversational)

INTERESTS
• Machine Learning Research, Open Source Contribution, Hiking, Photography

REFERENCES
Available upon request
""".strip()

    run_resume_generation_example(
        resume=deidentified_resume,
        model="gpt-4o-mini",
        temperature=0.7,
    )
