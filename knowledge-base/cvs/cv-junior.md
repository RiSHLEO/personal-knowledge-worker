Rishabh Anup
Liverpool, UK | Ph: +44 7733738083 | Email: rishabh.anup@gmail.com | Github | LinkedIn
PROFESSIONAL SUMMARY
AI Engineer and Software Developer with an MSc in Data Science and Artificial Intelligence and a strong
foundation in software development. Experienced in building end-to-end machine learning pipelines, LLMpowered applications, and production-grade REST APIs. Specialised in RAG systems, from evaluation
using RAGAS metrics to advanced retrieval with hybrid search and re-ranking. Passionate about practical
AI engineering, agentic AI, and production-ready ML applications.
EDUCATION
MSc Data Science and Artificial Intelligence Sept 2024 – Dec 2025
University of Liverpool, Liverpool, UK
B-Tech Electronics and Communication Engineering Aug 2018 – Sept 2022
Sree Chitra Thirunal College of Engineering, Kerala, India
EMPLOYMENT HISTORY
Unity Developer Aug 2022 – Jan 2024
Travancore Analytics, Kerala, India
• Built and deployed production software systems for enterprise clients, delivering end-to-end solutions
from requirements to deployment across multiple hardware platforms (Meta Quest 2, Meta Quest Pro,
HoloLens 2).
• Designed and integrated REST API authentication systems managing user sessions and data
interactions, demonstrating backend integration and secure software development practices.
• Contributed to a multi-user collaborative platform handling real-time data synchronisation, dynamic
content loading via QR scanning, and state management across networked sessions.
TECHNICAL SKILLS
AI & Machine Learning: Python, OpenAI API, RAG, LangChain, ChromaDB, prompt engineering, scikitlearn, XGBoost, Pandas, NumPy, feature engineering, model evaluation.
AI Evaluation & Advanced Retrieval: RAGAS, hybrid search (BM25 + semantic), cross-encoder reranking, LLM-as-judge evaluation.
AI Tools & Frameworks: Streamlit, FastAPI, OpenAI Whisper, vector databases.
Software Development: REST API design, Pydantic, pytest, Git, SQL (basic), C#.
DevOps & Cloud: Docker, GitHub Actions, CI/CD pipelines.
PROJECTS
Job Application Assistant | GitHub
• Built a production-grade AI system that analyses CVs against job descriptions, returning match
scores, skill gap analysis, and tailored cover letters, reducing manual application preparation time
from hours to minutes.
• Implemented a FastAPI backend with Pydantic validation, Docker containerisation, and GitHub
Actions CI/CD with 6 automated tests, demonstrating production-ready engineering practices
including auto-generated Swagger documentation.
• Separated frontend and backend concerns, Streamlit UI consuming a REST API, enabling the AI
analysis layer to be consumed by any client application independently.
RAG Evaluation Dashboard | GitHub | Live App
• Built an automated evaluation system that objectively measures RAG pipeline quality across
faithfulness, relevancy, precision, and recall, metricreplacing subjective manual testing with
quantifiable metrics.
• Ran systematic experiments improving overall RAG quality from 0.66 to 0.83, discovering that prompt
engineering alone improved faithfulness from 0.59 to 0.91, proving generation failures were more
impactful than retrieval failures..
• Implemented LLM-as-judge evaluation enabling any RAG system to be benchmarked objectively,
identifying exactly which pipeline component is failing before deployment.
Advanced RAG System | GitHub | Live App
• Built a production RAG system that directly fixed weaknesses identified through systematic evaluation
recovering previously unanswerable questions through hybrid BM25 and semantic search.
• Improved context recall from 0.62 to 0.88, enabling reliable retrieval of specific financial figures and
tabular data that semantic search alone consistently missed.
• Demonstrated through controlled experiments that advanced retrieval involves genuine engineering
tradeoffs, documenting when and why each technique helps or hurts performance.
Meeting Intelligence System | GitHub | Live App
• Built an end-to-end meeting automation system that transforms any audio recording into structured
action items, decisions, and a ready-to-send follow-up email, eliminating manual meeting
documentation entirely.
• Transcribes 30+ minute recordings in under 5 minutes using OpenAI Whisper, making the system
viable at enterprise scale.
• Engineered deterministic structured JSON extraction ensuring consistent output format across
repeated runs critical for downstream automation and integration with task management systems.
Customer Churn Predictor | GitHub | Live App
• Built an ML system that identifies telecom customers at risk of churning before they leave, enabling
targeted retention interventions rather than reactive responses.
• Achieved 74% recall on churners by optimising decision threshold for the business-critical metric,
correctly identifying three quarters of customers who would have left without intervention.
• Deployed as a live application with real-time risk scoring and recommended retention actions, making
ML predictions actionable for non-technical business users.