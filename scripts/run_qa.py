from dotenv import load_dotenv
from jinja2 import Template

# Import LLM client
from langchain_openai.chat_models import ChatOpenAI

from resources.prompts.qa.question_answering import SYSTEM_PROMPT_QA, USER_MESSAGE_QA

load_dotenv()


def extract_answer_and_explanation(model_answer: str):
    """
    Extract short answer and explanation from model response.
    Expected format:
    ## Short Answer
    [answer text]

    ## Explanation
    [explanation text]
    """
    if model_answer is None:
        return "Not Answered", "Not Answered"

    lines = model_answer.splitlines()
    short_answer = ""
    explanation = ""
    in_short_answer = False
    in_explanation = False

    for line in lines:
        stripped_leading = line.lstrip()
        if stripped_leading.startswith("## Short Answer"):
            in_short_answer = True
            in_explanation = False
            continue
        elif stripped_leading.startswith("## Explanation"):
            in_short_answer = False
            in_explanation = True
            continue

        if in_short_answer:
            short_answer += line.strip() + " "
        elif in_explanation:
            explanation += line.strip() + " "

    short_answer = short_answer.strip()
    explanation = explanation.strip()

    if short_answer or explanation:
        if not short_answer:
            short_answer = "Not Answered"
        if not explanation:
            explanation = "Not Answered"
        return short_answer, explanation

    # Fallback: return raw response
    raw = model_answer.strip()
    if raw == "":
        return "Not Answered", "Not Answered"
    return raw, "Not Answered"


def generate_qa_answer(
    model: str,
    job_description: str,
    resume: str,
    question: str,
    temperature: float = 0.0,
):
    """
    Generate QA answer using OpenAI model.

    Args:
        model: OpenAI model name (e.g., "gpt-4o-mini", "gpt-4o")
        job_description: Job description text
        resume: Resume text
        question: Question to answer
        temperature: Temperature for generation

    Returns:
        tuple: (short_answer, explanation)
    """
    # Initialize OpenAI client
    llm = ChatOpenAI(model_name=model, verbose=True, temperature=temperature)

    # Prepare prompts
    user_message_template = Template(USER_MESSAGE_QA)
    user_message = user_message_template.render(
        job_description=job_description,
        resume=resume,
        question=question,
    )

    # Create messages
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT_QA},
        {"role": "user", "content": user_message},
    ]

    # Generate answer
    try:
        response = llm.invoke(input=messages)
        model_answer = response.content
    except Exception as e:
        raise Exception(f"Error generating answer with model {model}: {str(e)}") from e

    # Extract structured answer
    short_answer, explanation = extract_answer_and_explanation(model_answer)

    return short_answer, explanation


def run_qa_example(
    job_description: str, resume: str, question: str, model: str = "gpt-4o-mini"
):
    """
    Run a simple QA example and display results.

    Args:
        job_description: Job description text
        resume: Resume text
        question: Question to answer
        model: Model to use for generation
    """
    print("\n" + "=" * 80)
    print("💼 Job Resume QA System".center(80))
    print("=" * 80)
    print(f"\n🤖 Model: {model}")
    print("\n📋 Job Description:")
    print(
        f"   {job_description[:200]}..."
        if len(job_description) > 200
        else f"   {job_description}"
    )
    print("\n📄 Resume:")
    print(f"   {resume[:200]}..." if len(resume) > 200 else f"   {resume}")
    print("\n❓ Question:")
    print(f"   {question}")
    print("\n🔄 Generating answer...")

    # Generate answer
    short_answer, explanation = generate_qa_answer(
        model=model,
        job_description=job_description,
        resume=resume,
        question=question,
        temperature=0.0,
    )

    print("\n✅ Short Answer:")
    print(f"   {short_answer}")
    print("\n📝 Explanation:")
    print(f"   {explanation}")
    print("=" * 80 + "\n")


if __name__ == "__main__":
    # Example job description
    job_description = """
    Senior Software Engineer - AI/ML Team
    
    We are seeking an experienced Senior Software Engineer to join our AI/ML team. 
    The ideal candidate will have strong experience in Python, machine learning frameworks 
    (TensorFlow, PyTorch), and cloud platforms (AWS, GCP). You will be responsible for 
    designing and implementing scalable ML systems, working with large datasets, and 
    collaborating with cross-functional teams.
    
    Requirements:
    - 5+ years of software engineering experience
    - Strong proficiency in Python and ML frameworks
    - Experience with cloud platforms and distributed systems
    - Bachelor's degree in Computer Science or related field
    """

    # Example resume
    resume = """
    John Doe
    Software Engineer
    
    Experience:
    - Senior Software Engineer at Tech Corp (2020-2024)
      * Developed ML pipelines using Python and TensorFlow
      * Deployed models on AWS using SageMaker
      * Led team of 3 engineers on recommendation system project
    
    - Software Engineer at StartupXYZ (2018-2020)
      * Built data processing pipelines with Python and Spark
      * Implemented REST APIs using Flask
    
    Education:
    - B.S. in Computer Science, University of Technology (2018)
    
    Skills: Python, TensorFlow, PyTorch, AWS, Docker, SQL
    """

    # Example question
    question = "Does the candidate have experience with machine learning frameworks?"

    # Run QA example
    run_qa_example(
        job_description=job_description,
        resume=resume,
        question=question,
        model="gpt-4o-mini",
    )
