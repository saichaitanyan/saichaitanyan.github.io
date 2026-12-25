# Sai Chaitanya Nare

Senior Software Engineer with 9+ years of experience modernizing legacy enterprise platforms and building serverless, event-driven systems. I currently design agent-first operations software at JPMorgan Chase and build AI tools for developers.

- LinkedIn: https://www.linkedin.com/in/nschaitanya
- GitHub: https://github.com/saichaitanyan
- Website: https://saichaitanyan.github.io/

## Featured Work

### Ask Gita

RAG chatbot | Personal project

A chatbot that answers everyday questions with cited Bhagavad Gita verses.

How it works:

- A Python service retrieves relevant verses from Qdrant using BGE embeddings
- A Spring Boot gateway builds the grounded prompt and calls a hosted LLM
- Prompts are limited to the retrieved verses and require chapter-and-verse citations
- Timeouts, a circuit breaker and a concurrency limit protect the LLM calls

Technologies: Spring Boot, Python, FastAPI, Qdrant, RAG

### QMD UI

Local document search | Open source

A web app over the open-source qmd search engine, for private keyword and semantic search of documents on your own machine.

What I built:

- Search interface with keyword and semantic modes
- Document collection management
- Automatic Word-to-Markdown conversion

Technologies: Node.js, Express, JavaScript, Semantic search

Source: https://github.com/saichaitanyan/qmd-ui

## Approach

I focus on building systems that balance scalability, usability, and developer experience. My work often involves transforming complex backend capabilities into intuitive products.

Currently focused on RAG, multi-agent workflows and keeping humans in control of AI agents.

## Experience

### Senior Software Engineer — JPMorgan Chase

Aug 2024 – Present

- Designing an agent-first operations platform with human veto and kill-switch controls, now in architecture review
- Built a multi-agent GitHub Copilot workflow and a VS Code extension, each used by 30+ team members
- Extracted production Spring Boot APIs from a stored-procedure-driven .NET monolith
- Led the .NET 6 to 8 upgrade of a platform managing an estimated 130,000 devices across 5,000+ bank branches

### Lead Engineer — TekVizion

Apr 2022 – Aug 2024

- Led a team of 4 engineers and mentored 2
- Designed a central serverless backend on Azure Functions, Service Bus and PostgreSQL
- Established CI/CD pipelines that cut deployment time by 70% and supported 40+ zero-downtime deployments a week
- Rebuilt Power BI dashboards in JavaScript, cutting load time from 2 minutes to under 3 seconds

### Software Engineer — TekVizion

Aug 2019 – Apr 2022

- Built a SaaS portal with Angular and Azure Functions
- Built Spring Boot REST APIs integrated with OCR services
- Refactored monolithic components into microservices

### Software Developer — NB Technologies

Jul 2017 – Jul 2019

- Developed web applications end to end with Angular and Spring Boot
- Built Android and iOS apps with Ionic, and web features on the MEAN stack

## Skills

- AI: RAG, Semantic search, Vector databases, Multi-agent workflows, GitHub Copilot
- Architecture: Microservices, Event-driven systems, Serverless, Legacy modernization
- Cloud and DevOps: Azure, Cloud Foundry, Docker, CI/CD, AWS (Certified Cloud Practitioner)
- Languages and frameworks: Java, Spring Boot, C#, .NET, Python, Node.js, TypeScript, Angular
- Data and messaging: PostgreSQL, SQL Server, MongoDB, RabbitMQ

## Education

### B.Tech in Electrical and Electronics Engineering

Sree Venkateswara College of Engineering (JNTU Anantapur) | 2012 – 2016
