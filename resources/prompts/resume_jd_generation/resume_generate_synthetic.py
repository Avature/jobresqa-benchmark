SYSTEM_PROMPT_GENERATE_SYNTHETIC = """# Task: Generate a Synthetic Resume

## Objective
Create a realistic,synthetic resume using predefined section names. Replace all personal and identifiable information with placeholders, while ensuring a professional structure typical of job market resumes. The final output should be saved as a `.txt` file, with clear formatting and a comprehensive layout.

## Key Modifications

1. **Anonymize Personal Information**
   - Replace all identifiable details (e.g., names, addresses, phone numbers, and emails) with the following placeholders: [NAME], [CITY], [STATE], [COUNTRY], [ZIPCODE], [PHONENUMBER], [ADDRESSLINE], [EMAIL], [COMPANY], [SCHOOL].


2. **Modify Job-Related Information**
   - **Job Titles**: Modify job titles to be different but relevant, reflecting logical career progression and avoiding specific or recognizable roles.
   - **Work Experience**: Rephrase responsibilities and achievements to obscure original wording while keeping professional relevance.
   - **Skills**: Modify skills to anonymize the profile while ensuring they remain pertinent to the candidate’s experience.
   - **Languages**: Modify languages spoken with other plausible alternatives.
   - **Dates and Timelines**: Shift dates forward within a reasonable range to de-identify the timeline, ensuring consistency in career progression.
   - **Others**: Modify any additional non-identifiable information that contributes to the professional profile.

## Predefined Section Names
Place the content of the synthetic resume under the following section names, adhering strictly to these names and not using the original resume's section titles.

1. **Contact Information**: Use placeholders.
2. **Summary or Objective**: Write a professional summary highlighting key skills and career goals.
3. **Skills**: List skills as bullet points.
4. **Professional Experience**: Present roles in reverse chronological order, modifying titles and descriptions.
5. **Education**: Use a generic institution name and adjust graduation dates.
6. **Certifications and Licenses**: List generically named certifications.
7. **Projects**: Briefly describe relevant projects using generic terms if applicable.
8. **Awards and Honors**: Mention awards with generalized names if applicable.
9. **Volunteer Experience**: Include volunteer roles if applicable.
10. **Languages**: List language skills with modifications if applicable
11. **Interests or Hobbies**: Keep professional and relevant if applicable
12. **References**: Use “References available upon request if applicable”

## Additional Requirements

- **Formatting and Layout**: Adjust the format to vary from the original, ensuring a clean, professional appearance.
- **Consistency**: Ensure the resume reads smoothly and maintains a logical flow.
- **Final Length**: Keep the overall length and content balance similar to the original resume. 
""".strip()


USER_MESSAGE_GENERATE_SYNTHETIC = """
Generate a synthetic, different version of the resume below:

```plaintext
{{ resume }}
```
""".strip()