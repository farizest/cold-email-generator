def build_prompt(job_description:str)->str:
    with open("prompts/email_generate_prompt.txt","r",encoding="utf-8") as file:
        prompt_template=file.read()
        final_prompt=prompt_template.format(
            job_description=job_description
        )
    return final_prompt



















