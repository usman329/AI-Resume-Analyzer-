# Central job roles configuration used by the resume analyzer
# Keep this file a plain Python dict so it can be imported safely.

JOB_ROLES = {
    "Software Development": {
        "Frontend Developer": {
            "required_skills": ["HTML", "CSS", "JavaScript", "React", "TypeScript"],
            "description": "Build web user interfaces",
            "sections": ["Technical Skills", "Projects", "Work Experience"]
        },
        "Backend Developer": {
            "required_skills": ["Python", "Java", "Node.js", "SQL"],
            "description": "Build server-side services",
            "sections": ["Technical Skills", "System Design", "Work Experience"]
        },
        "Full Stack Developer": {
            "required_skills": ["Frontend", "Backend", "Databases", "APIs"],
            "description": "Work across frontend and backend",
            "sections": ["Technical Skills", "Projects", "Work Experience"]
        },
        "Mobile Developer": {
            "required_skills": ["Swift", "Kotlin", "Flutter", "React Native"],
            "description": "Create native or cross-platform mobile apps",
            "sections": ["Technical Skills", "Mobile Projects", "Work Experience"]
        },
        "Embedded Engineer": {
            "required_skills": ["C", "C++", "RTOS", "Embedded Linux"],
            "description": "Develop firmware and embedded systems",
            "sections": ["Technical Skills", "Firmware Projects", "Work Experience"]
        },
        "Game Developer": {
            "required_skills": ["Unity", "Unreal", "C#", "C++"],
            "description": "Develop games and interactive experiences",
            "sections": ["Technical Skills", "Game Projects", "Work Experience"]
        },
        "QA Engineer": {
            "required_skills": ["Test Automation", "Selenium", "PyTest"],
            "description": "Ensure software quality through testing",
            "sections": ["Technical Skills", "Testing Projects", "Work Experience"]
        },
        "DevOps Engineer": {
            "required_skills": ["Docker", "Kubernetes", "CI/CD", "Terraform"],
            "description": "Automate deployments and manage infrastructure",
            "sections": ["Technical Skills", "DevOps Projects", "Work Experience"]
        }
    },
    "Data & Machine Learning": {
        "Data Scientist": {
            "required_skills": ["Python", "Pandas", "Machine Learning", "Statistics"],
            "description": "Extract insights and build models",
            "sections": ["Technical Skills", "Projects", "Research"]
        },
        "Data Engineer": {
            "required_skills": ["ETL", "Spark", "SQL", "Data Warehousing"],
            "description": "Build and maintain data pipelines",
            "sections": ["Technical Skills", "Data Projects", "Work Experience"]
        },
        "ML Engineer": {
            "required_skills": ["TensorFlow", "PyTorch", "MLOps"],
            "description": "Productionize machine learning models",
            "sections": ["Technical Skills", "ML Projects", "Work Experience"]
        },
        "Data Analyst": {
            "required_skills": ["SQL", "Excel", "Data Visualization"],
            "description": "Analyze business data and build reports",
            "sections": ["Technical Skills", "Dashboards", "Work Experience"]
        }
    },
    "Cloud & Infrastructure": {
        "Cloud Architect": {
            "required_skills": ["AWS", "Azure", "GCP", "IaC"],
            "description": "Design cloud solutions",
            "sections": ["Technical Skills", "Cloud Projects", "Certifications"]
        },
        "Site Reliability Engineer": {
            "required_skills": ["Linux", "Monitoring", "Automation"],
            "description": "Maintain reliability and performance",
            "sections": ["Technical Skills", "SRE Projects", "Work Experience"]
        },
        "Platform Engineer": {
            "required_skills": ["Kubernetes", "CI/CD", "Platform Automation"],
            "description": "Build developer platforms and tooling",
            "sections": ["Technical Skills", "Platform Projects", "Work Experience"]
        }
    },
    "Security": {
        "Security Analyst": {
            "required_skills": ["Network Security", "SIEM", "Incident Response"],
            "description": "Detect and respond to threats",
            "sections": ["Technical Skills", "Security Projects", "Certifications"]
        },
        "Penetration Tester": {
            "required_skills": ["Ethical Hacking", "Vulnerability Assessment"],
            "description": "Assess systems for vulnerabilities",
            "sections": ["Technical Skills", "Pen Tests", "Certifications"]
        },
        "Security Engineer": {
            "required_skills": ["Security Architecture", "Hardening", "IAM"],
            "description": "Design and implement security controls",
            "sections": ["Technical Skills", "Security Projects", "Work Experience"]
        }
    },
    "Product & Design": {
        "UI Designer": {
            "required_skills": ["Figma", "Sketch", "Visual Design"],
            "description": "Design user interfaces and visuals",
            "sections": ["Portfolio", "Design Projects", "Work Experience"]
        },
        "UX Researcher": {
            "required_skills": ["User Research", "Usability Testing", "Wireframing"],
            "description": "Study users and validate designs",
            "sections": ["Research", "Case Studies", "Work Experience"]
        },
        "Product Manager": {
            "required_skills": ["Roadmapping", "Analytics", "Stakeholder Management"],
            "description": "Define product strategy and execution",
            "sections": ["Product Work", "Metrics", "Work Experience"]
        }
    },
    "Business & Operations": {
        "Project Manager": {
            "required_skills": ["Agile", "Scrum", "Planning"],
            "description": "Plan and deliver projects",
            "sections": ["Management Skills", "Project History", "Certifications"]
        },
        "Business Analyst": {
            "required_skills": ["Requirements Analysis", "SQL", "Stakeholder Management"],
            "description": "Translate business needs into requirements",
            "sections": ["Analysis Projects", "Work Experience"]
        },
        "HR Manager": {
            "required_skills": ["Recruiting", "Employee Relations"],
            "description": "Manage HR processes and people",
            "sections": ["HR Projects", "Work Experience"]
        }
    }
}
