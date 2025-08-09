from app import app, db
from models import (Admin, PersonalInfo, ProfessionalSummary, SkillCategory, 
                   Skill, Experience, Achievement, Education, Language, Hobby, BlogPost)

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
        
        # Add sample blog posts
        if not BlogPost.query.first():
            blog_posts = [
                {
                    'title': 'Building Scalable Python Applications with Flask',
                    'slug': 'building-scalable-python-applications-flask',
                    'excerpt': 'Learn how to structure and scale Flask applications for production environments with best practices and real-world examples.',
                    'content': '''<h2>Introduction</h2>
<p>Flask is a lightweight and flexible web framework that provides developers with the tools to build robust web applications. In this article, we'll explore best practices for building scalable Flask applications.</p>

<h2>Project Structure</h2>
<p>A well-organized project structure is crucial for maintainability:</p>
<pre><code>
app/
├── __init__.py
├── models.py
├── routes.py
├── templates/
└── static/
</code></pre>

<h2>Database Design</h2>
<p>Using SQLAlchemy ORM provides a clean interface for database operations. Here's an example model:</p>
<pre><code>
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
</code></pre>

<h2>Conclusion</h2>
<p>Following these patterns will help you build maintainable and scalable Flask applications that can grow with your needs.</p>''',
                    'tags': 'python, flask, web-development, scalability',
                    'published': True,
                    'order': 1
                },
                {
                    'title': 'DevOps Automation with Python and AWS',
                    'slug': 'devops-automation-python-aws',
                    'excerpt': 'Discover how to automate your DevOps workflows using Python scripts and AWS services for efficient infrastructure management.',
                    'content': '''<h2>Overview</h2>
<p>Automation is the key to efficient DevOps operations. Python provides excellent libraries for AWS automation, making infrastructure management more reliable and repeatable.</p>

<h2>Getting Started with Boto3</h2>
<p>Boto3 is the AWS SDK for Python. Here's how to get started:</p>
<pre><code>
import boto3

# Initialize EC2 client
ec2 = boto3.client('ec2')

# List all instances
response = ec2.describe_instances()
</code></pre>

<h2>Infrastructure as Code</h2>
<p>Using CloudFormation templates with Python automation provides version-controlled infrastructure:</p>
<blockquote>
"Infrastructure as Code treats infrastructure like software, bringing the benefits of version control, testing, and automation to infrastructure management."
</blockquote>

<h2>Best Practices</h2>
<ul>
<li>Use IAM roles and policies for security</li>
<li>Implement proper error handling</li>
<li>Log all operations for audit trails</li>
<li>Use environment-specific configurations</li>
</ul>''',
                    'tags': 'python, devops, aws, automation, infrastructure',
                    'published': True,
                    'order': 2
                },
                {
                    'title': 'AI and Machine Learning Integration in Web Applications',
                    'slug': 'ai-ml-integration-web-applications',
                    'excerpt': 'Explore how to integrate AI and machine learning models into web applications for intelligent user experiences.',
                    'content': '''<h2>The Rise of AI in Web Development</h2>
<p>Artificial Intelligence and Machine Learning are transforming how we build web applications. From chatbots to recommendation systems, AI integration is becoming essential.</p>

<h2>Popular ML Libraries</h2>
<p>Several Python libraries make ML integration straightforward:</p>
<ul>
<li><strong>TensorFlow</strong> - Google's open-source ML platform</li>
<li><strong>PyTorch</strong> - Facebook's dynamic neural network library</li>
<li><strong>scikit-learn</strong> - Simple and efficient ML tools</li>
<li><strong>Transformers</strong> - Hugging Face's NLP library</li>
</ul>

<h2>Integration Strategies</h2>
<p>There are several approaches to integrate ML models:</p>
<ol>
<li>Direct API integration</li>
<li>Microservices architecture</li>
<li>Edge computing deployment</li>
<li>Cloud-based ML services</li>
</ol>

<h2>Real-world Example</h2>
<p>Here's a simple Flask endpoint that uses a pre-trained model:</p>
<pre><code>
from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)
model = joblib.load('trained_model.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    prediction = model.predict([data['features']])
    return jsonify({'prediction': prediction[0]})
</code></pre>''',
                    'tags': 'ai, machine-learning, web-development, python, tensorflow',
                    'published': False,  # Draft post
                    'order': 3
                }
            ]
            
            for post_data in blog_posts:
                post = BlogPost(**post_data)
                db.session.add(post)
        
        db.session.commit()
        print("Database initialized with sample data!")

if __name__ == '__main__':
    init_database()
