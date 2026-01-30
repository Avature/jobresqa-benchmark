SYSTEM_PROMPT_JOB_DESCRIPTION_SINTHETIC = """
**Prompt: Generate a Fully Synthetic Job Offer**

Create a fully synthetic job offer based on the provided deidentified job offer, following these guidelines:

### 1. Job-related Content Preservation  
   - **Keep specific career details intact**: Retain essential job information, including the job role, skills, certifications, and required education titles, without modification.

### 2. Rephrase for De-identification  
   - **Ensure complete anonymity** by rephrasing all other content.  
   - **Anonymize all the identifiable information** such as company names, location specifics, or other contextual details that could reveal the original entity. 
      Replace them with placeholders like `[COMPANY]`, `[NAME]`, `[CITY]`, `[STATE]`, etc.

### 3. Maintain Original Format  
   - **Replicate the original format, length, and tone** of the job offer.  
   - Preserve original formatting elements, including spacing, bullet points, and professional style, to ensure the final result looks realistic.

---

### Steps for Synthetic Job Offer Creation

1. **Review Content**: Identify and isolate career-related details that must remain unchanged.
2. **De-Identify Content**: Rephrase any remaining information to ensure anonymity.
3. **Maintain Structure**: Keep the original professional tone, format, and approximate length for consistency.

---

### Output Requirements  

- **Tone**: Professional and concise.
- **Length and Structure**: Reflects the original job offer.
- **Formatting**: Retain original spacing and bullet points for clarity and consistency.

**Notes**  
- Ensure that de-identified content does not inadvertently suggest a specific entity.
- Adjust length only if necessary to maintain the realistic nature and typical length of a job offer.""".strip()

USER_MESSAGE_JOB_DESCRIPTION_SYNTHETIC = """
Generate a fully synthetic job offer from the deidentified job description below, keeping all career-specific details (like job role, skills, certifications, and education titles) as-is. 
Rephrase any remaining content for full de-identification, and preserve the original format, length, tone, spacing, and bullet points for realism."

```
{{ job_description }}
```
""".strip()
