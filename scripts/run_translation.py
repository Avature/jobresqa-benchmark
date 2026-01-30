from src.tear_human_in_the_loop import generate_ans, TEaR
from dotenv import load_dotenv
from pathlib import Path
import os

load_dotenv()

REPO_DIR = Path(os.getenv("REPO_DIR"))
MQM_ANNOTATION_DIR = REPO_DIR / "resources" / "mqm_annotation"
TEAR_PROMPTS_DIR = REPO_DIR / "resources" / "prompts" / "tear_human_in_the_loop"


def translate_tear(src_text):
    # Set arguments
    lang_pair = "en-es"
    src_lang = "English"
    tgt_lang = "Spanish"
    model = "gpt-4o-mini"
    translate_strategy = "zero-shot"
    estimate_strategy = "few-shot"
    refine_strategy = "few-shot"
    prompt_path = TEAR_PROMPTS_DIR

    # Initialize TEaR instances
    T = TEaR(
        lang_pair=lang_pair,
        model=model,
        module="translate",
        strategy=translate_strategy,
        prompt_path=prompt_path,
    )
    E = TEaR(
        lang_pair=lang_pair,
        model=model,
        module="estimate",
        strategy=estimate_strategy,
        prompt_path=prompt_path,
    )
    R = TEaR(
        lang_pair=lang_pair,
        model=model,
        module="refine",
        strategy=refine_strategy,
        prompt_path=prompt_path,
    )

    # Load examples and set up the parser
    json_parser, json_output_instructions = T.set_parser()
    
    mqm_human_translation_examples_path = MQM_ANNOTATION_DIR / "mqm_human_translations.en-es.txt"
    with open(mqm_human_translation_examples_path, "r", encoding="utf-8") as f:
        mqm_human_translation_examples = f.read().strip()

    # Translate
    T_messages = T.fill_prompt(
        src_lang,
        tgt_lang,
        src_text,
        json_output_instructions,
        few_shot_examples=mqm_human_translation_examples if not translate_strategy == "zero-shot" else None,
    )
    hyp = generate_ans(model, "translate", T_messages, json_parser)

    # Estimate
    json_parser, json_output_instructions = E.set_parser()

    mqm_human_error_examples_path = MQM_ANNOTATION_DIR / "mqm_human_errors.en-es.txt"
    with open(mqm_human_error_examples_path, "r", encoding="utf-8") as f:
        mqm_human_error_examples = f.read().strip()

    mqm_errors_categories_path = MQM_ANNOTATION_DIR / "mqm_error_categories.txt"
    with open(mqm_errors_categories_path, "r", encoding="utf-8") as f:
        mqm_errors_categories = f.read().strip()

    E_messages = E.fill_prompt(
        src_lang,
        tgt_lang,
        src_text,
        json_output_instructions,
        hyp=hyp,
        few_shot_examples=mqm_human_error_examples,
        mqm_errors_categories=mqm_errors_categories,
    )
    mqm_info, nc = generate_ans(model, "estimate", E_messages, json_parser)

    # Refine if necessary
    if nc == 1:
        json_parser, json_output_instructions = R.set_parser()
        R_messages = R.fill_prompt(
            src_lang,
            tgt_lang,
            src_text,
            json_output_instructions,
            hyp=hyp,
            mqm_info=mqm_info,
            few_shot_examples=mqm_human_translation_examples,
        )
        cor = generate_ans(model, "refine", R_messages, json_parser)
    elif nc == 0:
        cor = hyp

    # Display translation results
    print("\n" + "="*80)
    print("🔄 TEaR Human-in-the-Loop Translation".center(80))
    print("="*80)
    print(f"\n🤖 Model: {model}")
    print("\n📝 Original Source Text:")
    print(f"   {src_text}\n")
    print("🌐 Machine Translation (Hypothesis):")
    print(f"   {hyp}\n")
    if nc == 1:
        print("✅ Refined Translation (Correction):")
        print(f"   {cor}\n")
        print(f"⚠️  Quality Issues Found: {nc} (Refinement Applied)")
    else:
        print("✅ Final Translation:")
        print(f"   {cor}\n")
        print(f"✨ Quality Issues Found: {nc} (No Refinement Needed)")
    print("\n📊 MQM Quality Assessment:")
    print(f"   {mqm_info}")
    print("="*80 + "\n")


if __name__ == "__main__":
    resume_paragraph_en = "Diligent legal professional specializing in multifaceted corporate litigation, class-action suits involving shareholders, securities regulations, and employee benefits law. Provided representation across a spectrum of sectors including finance, hospitality, automotive, banking, pharmacy, and residential loans. Conducted defense for executive-level clientele in complex white-collar cases. Skilled in handling cases before numerous federal and state judicial bodies as well as arbitration committees."
    
    translate_tear(resume_paragraph_en)
