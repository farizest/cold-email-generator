from src.email_generator import generate_cold_email
def main():
    job_description = input("Enter job description:")
    email = generate_cold_email(job_description)
    print("\nGenerated Cold Email:\n")
    print(email)

if __name__ == "__main__":
    main()

