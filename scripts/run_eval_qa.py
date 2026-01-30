"""
QA Evaluation Script using LLM-as-a-Judge (G-Eval)

This script evaluates model-generated QA answers against human reference answers
using the G-Eval metric with deepeval.
"""

from dotenv import load_dotenv
from deepeval.test_case import LLMTestCase
from deepeval.metrics import GEval
from deepeval.metrics.g_eval import Rubric
from deepeval.test_case import LLMTestCaseParams

from resources.prompts.qa.question_answering import USER_MESSAGE_QA
from resources.prompts.qa.eval_question_answering import EVALUATION_STEPS

load_dotenv()


def format_answer(short_answer: str, explanation: str) -> str:
    """Format short answer and explanation into expected output format."""
    return (
        f"## Short Answer\n"
        f"{short_answer}\n\n"
        f"## Explanation\n"
        f"{explanation}\n"
    )


def format_input_context(question: str, job_description: str, resume: str) -> str:
    """Format the input context using the QA prompt template."""
    input_context = USER_MESSAGE_QA
    input_context = input_context.replace("{{ question }}", question)
    input_context = input_context.replace("{{ job_description }}", job_description)
    input_context = input_context.replace("{{ resume }}", resume)
    return input_context


def evaluate_single_answer(
    question: str,
    job_description: str,
    resume: str,
    expected_short_answer: str,
    expected_explanation: str,
    actual_short_answer: str,
    actual_explanation: str,
    model: str = "gpt-4o-mini",
    evaluation_steps: list = None,
):
    """
    Evaluate a single QA answer against a reference answer.

    Args:
        question: The question asked
        job_description: Job description text
        resume: Resume text
        expected_short_answer: Reference short answer
        expected_explanation: Reference explanation
        actual_short_answer: Model-generated short answer
        actual_explanation: Model-generated explanation
        model: OpenAI model to use as judge (default: gpt-4o-mini)
        evaluation_steps: List of evaluation steps for G-Eval (uses default if None)

    Returns:
        tuple: (score, reason)
    """
    if evaluation_steps is None:
        evaluation_steps = EVALUATION_STEPS

    # Initialize G-Eval metric
    correctness_metric = GEval(
        name="Correctness",
        evaluation_steps=evaluation_steps,
        model=model,
        evaluation_params=[
            LLMTestCaseParams.INPUT,
            LLMTestCaseParams.ACTUAL_OUTPUT,
            LLMTestCaseParams.EXPECTED_OUTPUT,
        ],
        rubric=[
            Rubric(score_range=(0, 2), expected_outcome="Factually incorrect."),
            Rubric(score_range=(3, 6), expected_outcome="Mostly correct."),
            Rubric(score_range=(7, 9), expected_outcome="Correct but missing minor details."),
            Rubric(score_range=(10, 10), expected_outcome="100% correct."),
        ],
        async_mode=False,
        verbose_mode=False,
    )

    # Format input context
    input_context = format_input_context(
        question=question, job_description=job_description, resume=resume
    )

    # Format expected and actual outputs
    expected_output = format_answer(expected_short_answer, expected_explanation)
    actual_output = format_answer(actual_short_answer, actual_explanation)

    # Create test case
    test_case = LLMTestCase(
        input=input_context,
        actual_output=actual_output,
        expected_output=expected_output,
    )

    # Measure
    correctness_metric.measure(test_case)

    return correctness_metric.score, correctness_metric.reason


if __name__ == "__main__":
    print("\n" + "=" * 80)
    print("🔍 QA Answer Evaluation System".center(80))
    print("=" * 80)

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
    
    Professional Experience:
    - Senior ML Engineer at TechCorp (2019-2024)
      * Developed production ML pipelines using TensorFlow and PyTorch
      * Deployed models on AWS using Docker and Kubernetes
      * Led team of 3 engineers on recommendation system project
    
    - Software Engineer at DataCo (2016-2019)
      * Built data processing pipelines in Python
      * Worked with large-scale distributed systems
    
    Education:
    - B.S. Computer Science, State University (2016)
    
    Skills: Python, TensorFlow, PyTorch, AWS, Docker, SQL
    """

    # Example question
    question = "Does the candidate have experience with machine learning frameworks?"

    # Expected (reference) answer
    expected_short_answer = "Yes"
    expected_explanation = """The candidate has extensive experience with machine learning frameworks. 
    According to the resume, John Doe worked as a Senior ML Engineer at TechCorp from 2019-2024, where he 
    "Developed production ML pipelines using TensorFlow and PyTorch." This directly matches the job requirement 
    for "Strong proficiency in Python and ML frameworks" which specifically mentions TensorFlow and PyTorch. 
    The candidate has 5+ years of experience with these frameworks in a production environment."""

    # Actual (model-generated) answer to evaluate
    actual_short_answer = "Yes"
    actual_explanation = """Yes, the candidate has experience with ML frameworks. The resume shows he used 
    TensorFlow and PyTorch at TechCorp where he built ML pipelines. This matches what the job description 
    requires for ML framework experience."""

    print("\n🤖 Evaluation Model: gpt-4o-mini")
    print("\n📋 Job Description:")
    print(f"   {job_description[:200]}...")
    print("\n📄 Resume:")
    print(f"   {resume[:200]}...")
    print("\n❓ Question:")
    print(f"   {question}")
    print("\n✅ Expected Answer:")
    print(f"   Short: {expected_short_answer}")
    print(f"   Explanation: {expected_explanation[:100]}...")
    print("\n🔄 Actual Answer (to evaluate):")
    print(f"   Short: {actual_short_answer}")
    print(f"   Explanation: {actual_explanation[:100]}...")
    print("\n⏳ Evaluating answer...")

    # Evaluate the answer
    score, reason = evaluate_single_answer(
        question=question,
        job_description=job_description,
        resume=resume,
        expected_short_answer=expected_short_answer,
        expected_explanation=expected_explanation,
        actual_short_answer=actual_short_answer,
        actual_explanation=actual_explanation,
        model="gpt-4o-mini",
    )

    print("\n📊 Evaluation Results:")
    print(f"   Score: {score}/10")
    print(f"   Reason: {reason}")
    print("=" * 80 + "\n")
