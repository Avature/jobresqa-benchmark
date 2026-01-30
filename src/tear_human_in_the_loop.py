import json
import os
import openai
import re
from langchain_aws import ChatBedrockConverse

import json_repair

from langchain_openai.chat_models import ChatOpenAI
from langchain.output_parsers import ResponseSchema, StructuredOutputParser
from langchain.prompts import PromptTemplate
from langchain_core.exceptions import OutputParserException
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
openai.api_key = os.environ["OPENAI_API_KEY"]
# Define model endpoints
MODEL_ENDPOINTS = {
    "openai": ["gpt-4", "gpt-4o", "gpt-4o-mini", "gpt-4.1", "gpt-4.1-mini", "gpt-5-mini"],
    "anthropic": ["claude-sonnet-4"],
}

MODEL_NAME_TO_AWS_BEDROCK = {
    "claude-sonnet-4": "us.anthropic.claude-sonnet-4-20250514-v1:0",
}
def extract_target_from_json_string(json_string):
    """
    Extract the "Target" content from a JSON string that might be embedded in markdown code blocks.

    Args:
        json_string (str): The input string that contains JSON with a "Target" field

    Returns:
        str: The extracted Target value or None if not found
    """
    # Extract the JSON part if embedded in markdown code blocks
    json_match = re.search(r"```json\s*(.*?)\s*```", json_string, re.DOTALL)
    if json_match:
        json_content = json_match.group(1)
    else:
        json_content = json_string

    # Remove line comments (// ...) before parsing
    json_content = re.sub(r"//.*?(\n|$)", "\n", json_content)

    # Clean up the JSON content
    json_content = json_content.strip()
    
    # Handle escaped double quotes (convert "" to ")
    json_content = json_content.replace('""', '"')
    
    # Try to fix common JSON formatting issues
    # Remove any trailing commas before closing braces/brackets
    json_content = re.sub(r',(\s*[}\]])', r'\1', json_content)

    try:
        # Parse the JSON content
        data = json.loads(json_content)
        # Extract the Target field
        if "Target" in data:
            return data["Target"]
        elif "Final Target" in data:
            return data["Final Target"]
        else:
            return None
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON: {e}")
        
        # Try alternative parsing approaches
        try:
            # Try to extract Target value using regex as fallback
            target_match = re.search(r'"Target"\s*:\s*"((?:[^"\\]|\\.)*)"', json_content, re.DOTALL)
            if target_match:
                target_value = target_match.group(1)
                # Unescape common escape sequences
                target_value = target_value.replace('\\"', '"').replace('\\n', '\n').replace('\\t', '\t')
                return target_value
            
            # Try to extract Final Target value using regex as fallback
            final_target_match = re.search(r'"Final Target"\s*:\s*"((?:[^"\\]|\\.)*)"', json_content, re.DOTALL)
            if final_target_match:
                target_value = final_target_match.group(1)
                # Unescape common escape sequences
                target_value = target_value.replace('\\"', '"').replace('\\n', '\n').replace('\\t', '\t')
                return target_value
        except Exception as regex_error:
            print(f"Regex fallback also failed: {regex_error}")
        
        # If all parsing fails, return None instead of the original content
        return None

def extract_errors_from_answer(json_string):
    """
    """
    # Extract the JSON part if embedded in markdown code blocks
    json_match = re.search(r"```json\s*(.*?)\s*```", json_string, re.DOTALL)
    if json_match:
        json_content = json_match.group(1)
    else:
        json_content = json_string

    # Remove line comments (// ...) before parsing
    json_content = re.sub(r"//.*?(\n|$)", "\n", json_content)

    # Clean up the JSON content
    json_content = json_content.strip()
    
    return json_content

def read_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def generate_ans(model, module, prompt, parser, temperature=0.0):

    if model in MODEL_ENDPOINTS["openai"]:
        llm = ChatOpenAI(model_name=model, verbose=True, temperature=temperature)
    elif model in MODEL_ENDPOINTS["anthropic"]:
        model_id = MODEL_NAME_TO_AWS_BEDROCK[model]
        llm = ChatBedrockConverse(model_id=model_id, region_name="us-west-2", verbose=True, temperature=0.0)
    else:
        raise AssertionError("please add your model in ter_lib.py")

    try:
        ans = llm.invoke(input=prompt)
        ans = ans.content
    except openai.APIConnectionError as e:
        raise openai.APIConnectionError(
            f"Failed to connect to OpenAI API. Please verify:\n"
            f"1. OPENAI_API_KEY is set in .env file\n"
            f"2. Your API key is valid\n"
            f"3. You have internet connectivity\n"
            f"Original error: {str(e)}"
        ) from e
    except Exception as e:
        raise Exception(f"Error generating answer with model {model}: {str(e)}") from e
    # print(prompt)

    if module == "translate":
        try:
            ans_dict = parser.parse(ans)
            ans_mt = ans_dict["Target"]

        except OutputParserException as e:
            print(f"Error parsing output: {e}")
            ans_mt = extract_target_from_json_string(ans)
            print(f"Fixed Translation: {ans_mt}")
        return ans_mt

    elif module == "estimate":
        try:
            ans_dict = parser.parse(ans)
        except OutputParserException as e:
            print(f"Error parsing output: {e}")
            ans = extract_errors_from_answer(ans)
            ans = json_repair.repair_json(ans)
            ans_dict = json_repair.loads(ans)
            if not ans_dict:
                print("Failed to repair JSON, returning empty list.")
                return [], 0
    
        # Check if there are any actual errors in any of the lists
        has_errors = False
        for severity_key, error_list in ans_dict.items():
            if isinstance(error_list, list):
                # Check each error in the list
                for error in error_list:
                    if isinstance(error, str):
                        error_text = error.lower().strip()
                        if error_text and error_text not in ["no-error", "no error", "", "null", "none"]:
                            has_errors = True
                            break
            elif isinstance(error_list, str):
                # Handle case where it's still a string instead of list
                error_text = error_list.lower().strip()
                if error_text and error_text not in ["no-error", "no error", "", "null", "none"]:
                    has_errors = True
                    break
            
            if has_errors:
                break
        
        nc = 1 if has_errors else 0
        return ans, nc

    elif module == "refine":
        try:
            ans_dict = parser.parse(ans)
            ans_mt = ans_dict["Final Target"]
            # print(f"Refine: {ans_mt}")
            return ans_mt
        except OutputParserException as e:
            print(f"Error parsing output: {e}")
            ans_mt = extract_target_from_json_string(ans)
            print(f"Fixed Refinement: {ans_mt}")
            return ans_mt


class DefaultPlaceholder(dict):
    def __missing__(self, key):
        return "{" + key + "}"


class TEaR:
    def __init__(
        self, lang_pair, model, module, strategy, prompt_path,
    ):
        self.lang_pair = lang_pair
        self.model = model
        self.module = module
        self.strategy = strategy
        self.prompt_path = prompt_path


        with open(
            os.path.join(prompt_path, f"{self.module}/{self.strategy}.txt"),
            "r",
            encoding="utf-8",
        ) as f:
            raw_template = f.read()
            
        self.template = self.form_template(raw_template)

    def form_template(self, raw_template):
        temp = PromptTemplate.from_template(template=raw_template)
        return temp
    
    def set_parser(self):
        if self.module == "translate":
            ans_schema = ResponseSchema(
                name="Target",
                description="The final translation. Please use escape characters for the quotation marks in the sentence.",
            )
            json_parser = StructuredOutputParser.from_response_schemas([ans_schema])
            json_output_instructions = json_parser.get_format_instructions()
        elif self.module == "estimate":
            cr = ResponseSchema(name="critical", description="List of critical errors with the format '{error_type - problematic target span}'", type="List[string]")
            mj = ResponseSchema(name="major", description="List of critical errors with the format '{error_type - problematic target span}'", type="List[string]")
            mn = ResponseSchema(name="minor", description="List of critical errors with the format '{error_type - problematic target span}'", type="List[string]")
            nt = ResponseSchema(name="neutral", description="List of critical errors with the format '{error_type - problematic target span}'", type="List[string]")

            ans_schema = [cr, mj, mn, nt]
            json_parser = StructuredOutputParser.from_response_schemas(ans_schema)
            json_output_instructions = json_parser.get_format_instructions()
        elif self.module == "refine":
            ans_schema = ResponseSchema(
                name="Final Target",
                description="The final translation. Please use escape characters for the quotation marks in the sentence.",
            )
            json_parser = StructuredOutputParser.from_response_schemas([ans_schema])
            json_output_instructions = json_parser.get_format_instructions()

        return json_parser, json_output_instructions

    def fill_prompt(
        self,
        src_lan,
        tgt_lan,
        src,
        json_output_instructions,
        few_shot_examples=None,
        hyp=None,
        mqm_info=None,
        mqm_errors_categories=None,
    ):
        if self.module == "translate":
            prompt_translate = self._fill_translate_prompt(
                src_lan, tgt_lan, src, json_output_instructions, few_shot_examples
            )
            return prompt_translate
        elif self.module == "estimate":
            prompt_estimate = self._fill_estimate_prompt(
                src_lan, tgt_lan, src, json_output_instructions, few_shot_examples, hyp, mqm_errors_categories
            )
            return prompt_estimate
        elif self.module == "refine":
            prompt_refine = self._fill_refine_prompt(
                src_lan, tgt_lan, src, json_output_instructions, few_shot_examples, hyp, mqm_info, mqm_errors_categories
            )
            return prompt_refine
    
    def _fill_translate_prompt(self, src_lan, tgt_lan, src, json_output_instructions, few_shot_examples=None):
        """Fill prompt template for translation module."""
        prompt = self.template.format(
            src_lan=src_lan,
            tgt_lan=tgt_lan,
            few_shot_examples=few_shot_examples,
            origin=src.strip(),
            format_instructions=json_output_instructions,
        )
        return prompt

    def _fill_estimate_prompt(self, src_lan, tgt_lan, src, json_output_instructions, few_shot_examples=None, hyp=None, mqm_errors_categories=None):
        """Fill prompt template for estimation module."""
        prompt = self.template.format(
            src_lan=src_lan,
            tgt_lan=tgt_lan,
            few_shot_examples=few_shot_examples,
            origin=src.strip(),
            trans=hyp,
            format_instructions=json_output_instructions,
            mqm_errors_categories=mqm_errors_categories,
        )
        return prompt

    def _fill_refine_prompt(self, src_lan, tgt_lan, src, json_output_instructions, few_shot_examples=None, hyp=None, mqm_info=None, mqm_errors_categories=None):
        """Fill prompt template for refinement module."""
        prompt = self.template.format(
            src_lan=src_lan,
            tgt_lan=tgt_lan,
            few_shot_examples=few_shot_examples,
            raw_src=src.strip(),
            raw_mt=hyp,
            sent_mqm=mqm_info,
            mqm_errors_categories=mqm_errors_categories,
            format_instructions=json_output_instructions,
        )
        return prompt