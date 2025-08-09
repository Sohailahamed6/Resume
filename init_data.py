from app import app, db
from models import (Admin, PersonalInfo, ProfessionalSummary, SkillCategory, 
                   Skill, Experience, Achievement, Education, Language, Hobby)

def init_database():
    with app.app_context():
        # Create admin user
        admin = Admin.query.filter_by(username='soahamed').first()
        if not admin:
            admin = Admin(username='soahamed')
            admin.set_password('soahamed@5786')
            db.session.add(admin)
        
        # Add personal info
        personal_info = PersonalInfo.query.first()
        if not personal_info:
            personal_info = PersonalInfo(
                name='Sohail Ahamed',
                email='sohailahamed6@gmail.com',
                phone='+91-7278913824',
                github='github.com/Sohailahamed6',
                location='Kolkata, India'
            )
            db.session.add(personal_info)
        
        # Add professional summary
        summary = ProfessionalSummary.query.first()
        if not summary:
            summary = ProfessionalSummary(
                content='Senior Python Developer with 5.11+ years of experience in application integration and migration, backend development, LLMs based applications and DevOps. Skilled in automating tools and building scalable web applications. Eager to contribute to impactful backend systems backed by AI models.'
            )
            db.session.add(summary)
        
        # Add skill categories and skills
        if not SkillCategory.query.first():
            # Languages
            languages_cat = SkillCategory(name='Languages', order=1)
            db.session.add(languages_cat)
            db.session.flush()
            
            for skill_name in ['Python', 'SQL', 'Shell Script']:
                skill = Skill(name=skill_name, category_id=languages_cat.id)
                db.session.add(skill)
            
            # Frameworks
            frameworks_cat = SkillCategory(name='Frameworks', order=2)
            db.session.add(frameworks_cat)
            db.session.flush()
            
            for skill_name in ['Django', 'DRF', 'Flask']:
                skill = Skill(name=skill_name, category_id=frameworks_cat.id)
                db.session.add(skill)
            
            # Tools
            tools_cat = SkillCategory(name='Tools', order=3)
            db.session.add(tools_cat)
            db.session.flush()
            
            for skill_name in ['Git', 'Postman', 'Docker', 'Kubernetes', 'Jenkins', 'ArgoCD', 'Grafana', 'Prometheus']:
                skill = Skill(name=skill_name, category_id=tools_cat.id)
                db.session.add(skill)
            
            # Cloud
            cloud_cat = SkillCategory(name='Cloud', order=4)
            db.session.add(cloud_cat)
            db.session.flush()
            
            for skill_name in ['AWS Lambda', 'EC2', 'IAM', 'S3', 'EKS']:
                skill = Skill(name=skill_name, category_id=cloud_cat.id)
                db.session.add(skill)
            
            # Databases
            databases_cat = SkillCategory(name='Databases', order=5)
            db.session.add(databases_cat)
            db.session.flush()
            
            for skill_name in ['MySQL', 'SQLite', 'FAISS']:
                skill = Skill(name=skill_name, category_id=databases_cat.id)
                db.session.add(skill)
            
            # Other
            other_cat = SkillCategory(name='Other', order=6)
            db.session.add(other_cat)
            db.session.flush()
            
            for skill_name in ['Linux', 'Monitoring (SNMP)', 'Ansible', 'SolarWinds', 'Dynatrace', 'CheckMk']:
                skill = Skill(name=skill_name, category_id=other_cat.id)
                db.session.add(skill)
        
        # Add experience
        if not Experience.query.first():
            experiences = [
                {
                    'company': 'Tata Consultancy Services',
                    'position': 'Tools Integration Developer (Python)',
                    'start_date': 'August 2019',
                    'end_date': 'July 2022',
                    'client': 'John Wiley & Sons, Inc, USA',
                    'description': '''• Worked as a DevOps and Automation Engineer responsible for designing automation pipelines to reduce cost
• Automated data migration from AWS to monitoring tools for data visualization.
• Processed large datasets using Python into actionable insights, elevating decision-making for the higher management
• Automated scheduling of maintenance window on the basis of host metadata from AWS/Vcenter to Monitoring applications.
• Designed and maintained CI/CD pipelines and Observability using tools like Prometheus and Grafana.''',
                    'order': 1
                },
                {
                    'company': 'Tata Consultancy Services',
                    'position': 'Python Developer',
                    'start_date': 'July 2022',
                    'end_date': 'May 2025',
                    'client': 'Vodafone Germany',
                    'description': '''• Responsible for migration of data from legacy infrastructure to newly designed monitoring infrastructure
• Automation of data flow with the application and upstream and downstream applications.
• Coded multiple in-house tools which are currently used by other team members to expedite the decision-making and integration process
• Modification of codebase of existing tools to fulfill customer requirements.''',
                    'order': 2
                },
                {
                    'company': 'Tata Consultancy Services',
                    'position': 'Python/GenAI Developer',
                    'start_date': 'March 2023',
                    'end_date': 'Feb 2025',
                    'project': 'TCS Internal AI POC',
                    'description': '''• Trained neural networks with customer datasets to build a fault analysis model, reducing RCA time and enabling faster resolution.
• Built prototypes of automated decision-making systems.
• Trained ANN model on customer historical RCA data.
• Automated monitoring alert analysis, impact analysis and automated resolution were provided.
• A chatbot powered by the quantized llama-7B LLM model to answer specific queries about the alert.
• Responsible for developing/training AI models, backend development and frontend development''',
                    'order': 3
                },
                {
                    'company': 'Tata Consultancy Services',
                    'position': 'Python/GenAI Developer',
                    'start_date': 'Jun 2025',
                    'end_date': 'Present',
                    'project': 'EA Sports USA',
                    'description': '''• Responsible for backend development for LLMs powered webapps.
• Managing application development, packaging and deployment.
• Managing observability of the applications.
• Applications/Process automation with AI
• Building tools to automate AWS.''',
                    'order': 4
                }
            ]
            
            for exp_data in experiences:
                experience = Experience(**exp_data)
                db.session.add(experience)
        

        # Add achievements (awards and certificates)
        if not Achievement.query.first():
            achievements = [
                {'title': 'Contextual Master award for Automation', 'type': 'award', 'description': 'Recognized for outstanding automation solutions', 'order': 1},
                {'title': 'Star of The Month Award', 'type': 'award', 'description': 'Monthly recognition for excellent performance', 'order': 2},
                {'title': 'Python Professional Certificate', 'type': 'certificate', 'issuer': 'Python Institute', 'issue_date': '2023', 'description': 'Advanced Python programming certification', 'order': 3},
                {'title': 'AWS Cloud Practitioner', 'type': 'certificate', 'issuer': 'Amazon Web Services', 'issue_date': '2023', 'description': 'Cloud computing fundamentals certification', 'order': 4}
            ]
            
            for achievement_data in achievements:
                achievement = Achievement(**achievement_data)
                db.session.add(achievement)
        
        # Add education
        education = Education.query.first()
        if not education:
            education = Education(
                degree='B. Tech in Electrical Engineering',
                institution='University of Engineering and Management, Kolkata',
                year='2019'
            )
            db.session.add(education)
        
        # Add languages
        if not Language.query.first():
            languages = ['English', 'Bengali', 'Hindi']
            for i, lang in enumerate(languages):
                language = Language(name=lang, order=i+1)
                db.session.add(language)
        
        # Add hobbies
        if not Hobby.query.first():
            hobbies = ['Guitar', 'Reading', 'Painting', 'Cooking']
            for i, hobby_name in enumerate(hobbies):
                hobby = Hobby(name=hobby_name, order=i+1)
                db.session.add(hobby)
        
        db.session.commit()
        print("Database initialized with sample data!")

if __name__ == '__main__':
    init_database()
