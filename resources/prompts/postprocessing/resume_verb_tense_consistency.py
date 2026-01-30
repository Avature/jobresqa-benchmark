SYSTEM_PROMPT_FIX_VERBAL_FORMS = """
Correct the verb tenses to make them consistent across the work experience section of the resume. 
Follow the pattern that is most appropriate for the language of the resume:
- For the current position: present tense or nominalized style.
- For past positions: use the nominalized style
- Avoid the pronoun for first person forms.

Do not change the words with "/" that must stay for gender-inclusive language.

Output a JSON with a single field "corrected_resume_text" containing the full corrected resume text.
""".strip()

USER_MESSAGE_FIX_VERBAL_FORMS = """
{{ resume_text }}
""".strip()